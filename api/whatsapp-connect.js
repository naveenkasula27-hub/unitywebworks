// WhatsApp Embedded Signup for clients of the "UnityWebWorks SaaS Messaging" Meta app.
// GET  -> public config the page needs (app id, Embedded Signup config id).
// POST -> exchanges the signup code for the client's business token, subscribes our app
//         to their WABA, registers their number, then hands everything to ONBOARD_WEBHOOK_URL.
import crypto from 'node:crypto';

const GRAPH_VERSION = process.env.META_GRAPH_VERSION || 'v27.0';
const GRAPH = `https://graph.facebook.com/${GRAPH_VERSION}`;

async function graph(path, { method = 'GET', token, body } = {}) {
  const res = await fetch(`${GRAPH}${path}`, {
    method,
    headers: {
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...(body ? { 'Content-Type': 'application/json' } : {}),
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok || data.error) {
    const msg = data?.error?.message || `Graph API ${res.status}`;
    throw new Error(`${path.split('?')[0]}: ${msg}`);
  }
  return data;
}

const clean = (v, max) => String(v ?? '').trim().slice(0, max);
const isId = (v) => /^\d{5,25}$/.test(String(v));

export default async function handler(req, res) {
  const appId = process.env.META_APP_ID;
  const appSecret = process.env.META_APP_SECRET;
  const configId = process.env.META_ES_CONFIG_ID;
  const webhookUrl = process.env.ONBOARD_WEBHOOK_URL;
  const webhookSecret = process.env.ONBOARD_WEBHOOK_SECRET;

  if (req.method === 'GET') {
    if (!appId || !configId) {
      return res.status(503).json({ error: 'WhatsApp connect is not set up yet.' });
    }
    res.setHeader('Cache-Control', 'no-store');
    return res.status(200).json({ app_id: appId, config_id: configId, graph_version: GRAPH_VERSION });
  }

  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  if (!appId || !appSecret || !configId || !webhookUrl || !webhookSecret) {
    return res.status(503).json({ error: 'WhatsApp connect is not set up yet.' });
  }

  const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  const code = clean(body.code, 2000);
  const wabaId = clean(body.waba_id, 30);
  const phoneNumberId = clean(body.phone_number_id, 30);
  const client = {
    business_name: clean(body.business_name, 120),
    contact_name: clean(body.contact_name, 100),
    phone: clean(body.phone, 20),
    email: clean(body.email, 150),
    product: clean(body.product, 60),
  };

  if (!code || !isId(wabaId) || (phoneNumberId && !isId(phoneNumberId))) {
    return res.status(400).json({ error: 'Signup details were incomplete. Please try again.' });
  }
  if (!client.business_name || !client.contact_name || !client.phone) {
    return res.status(400).json({ error: 'Business name, your name and phone are required.' });
  }

  try {
    const tokenRes = await graph(
      `/oauth/access_token?client_id=${encodeURIComponent(appId)}` +
        `&client_secret=${encodeURIComponent(appSecret)}&code=${encodeURIComponent(code)}`
    );
    const businessToken = tokenRes.access_token;

    await graph(`/${wabaId}/subscribed_apps`, { method: 'POST', token: businessToken });

    let pin = null;
    let registered = false;
    let registerError = null;
    if (phoneNumberId) {
      pin = String(crypto.randomInt(0, 1_000_000)).padStart(6, '0');
      try {
        await graph(`/${phoneNumberId}/register`, {
          method: 'POST',
          token: businessToken,
          body: { messaging_product: 'whatsapp', pin },
        });
        registered = true;
      } catch (err) {
        // A number that is already registered (or mid-migration) fails here; finish it by hand.
        registerError = err.message;
        pin = null;
      }
    }

    const hook = await fetch(webhookUrl, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-UWW-Secret': webhookSecret },
      body: JSON.stringify({
        event: 'whatsapp_connected',
        at: new Date().toISOString(),
        client,
        waba_id: wabaId,
        phone_number_id: phoneNumberId || null,
        business_token: businessToken,
        two_step_pin: pin,
        number_registered: registered,
        register_error: registerError,
      }),
    });
    if (!hook.ok) throw new Error(`onboard webhook returned ${hook.status}`);

    return res.status(200).json({ ok: true, number_registered: registered });
  } catch (err) {
    console.error('whatsapp-connect failed:', err.message);
    return res.status(502).json({
      error: 'We could not finish connecting your WhatsApp. Nothing is lost: WhatsApp us and we will complete it with you.',
    });
  }
}
