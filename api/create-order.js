// Creates a Razorpay order for a payment started from the website
// (a fixed pricing-card amount, or a custom amount on pay.html).
import Razorpay from 'razorpay';

export default async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  if (req.method === 'OPTIONS') {
    res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
    return res.status(204).end();
  }
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const keyId = process.env.RAZORPAY_KEY_ID;
  const keySecret = process.env.RAZORPAY_KEY_SECRET;
  if (!keyId || !keySecret) {
    return res.status(500).json({ error: 'Payments are not configured yet.' });
  }

  const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  const amountRupees = Number(body.amount);
  const label = String(body.label || 'UnityWebWorks payment').slice(0, 200);

  if (!Number.isFinite(amountRupees) || amountRupees < 1 || amountRupees > 1000000) {
    return res.status(400).json({ error: 'Enter a valid amount.' });
  }

  const amountPaise = Math.round(amountRupees * 100);

  try {
    const razorpay = new Razorpay({ key_id: keyId, key_secret: keySecret });
    const order = await razorpay.orders.create({
      amount: amountPaise,
      currency: 'INR',
      receipt: 'uww_' + Date.now(),
      notes: { label },
    });

    return res.status(200).json({
      order_id: order.id,
      amount: order.amount,
      currency: order.currency,
      key_id: keyId,
    });
  } catch (err) {
    console.error('create-order failed:', err);
    return res.status(500).json({ error: 'Could not start payment. Please try again.' });
  }
}
