(() => {
  const products = [
    {
      slug: 'bookings', name: 'WhatsApp Bookings', dashboard: 'Appointment schedule', column: 'Appointment',
      steps: [
        ['Choose a slot', 'The customer opens your booking link and picks an available time.'],
        ['Confirm the appointment', 'The appointment appears on your schedule and the customer receives a WhatsApp confirmation.'],
        ['Manage the visit', 'Your team sees the queue and can handle changes from the dashboard.']
      ],
      benefit: 'Reduce calls about availability and give staff a single schedule to check.',
      metrics: [['Confirmed', 'Confirmed'], ['Pending', 'Needs confirmation']],
      signal: 'Confirmed or completed appointments', positive: ['Confirmed', 'Completed'],
      action: 'Simulate a booking', prefix: 'BK', sample: ['Consultation · 3:30 pm', 'Confirmed'],
      rows: [['Consultation · 10:30 am', 'Confirmed'], ['Follow-up · 11:15 am', 'Pending'], ['Consultation · 2:00 pm', 'Cancelled']],
      transitions: { Pending: ['Confirmed', 'Confirm'], Confirmed: ['Completed', 'Complete'] }
    },
    {
      slug: 'labbook', name: 'LabBook', dashboard: 'Lab booking dashboard', column: 'Test and time',
      steps: [
        ['Pick a test', 'The patient chooses a test and selects an available time.'],
        ['Update the lab schedule', 'The new booking appears on the lab dashboard, and the patient receives a confirmation.'],
        ['Prepare for the visit', 'The lab checks upcoming bookings and sees which patients have checked in.']
      ],
      benefit: 'See what’s due today and answer fewer calls about available test slots.',
      metrics: [['Confirmed', 'Confirmed'], ['Checked in', 'Checked in']],
      signal: 'Patients already checked in', positive: ['Checked in'],
      action: 'Simulate a test booking', prefix: 'LB', sample: ['Blood count · 3:00 pm', 'Confirmed'],
      rows: [['Thyroid profile · 9:30 am', 'Checked in'], ['Blood count · 10:30 am', 'Confirmed'], ['Lipid profile · 2:00 pm', 'Confirmed']],
      transitions: { Confirmed: ['Checked in', 'Check in'] }
    },
    {
      slug: 'restaurant', name: 'Dumvaya Kitchen', dashboard: 'Kitchen and reservations', column: 'Order or reservation',
      steps: [
        ['Place an order', 'A guest opens the menu and places a takeaway order or requests a table.'],
        ['See the request at the counter', 'Staff see the new order or reservation in their owner workspace.'],
        ['Move it through the queue', 'The kitchen can track preparation and mark an order ready.']
      ],
      benefit: 'Give the kitchen and front desk one place to check what’s coming in and what’s ready.',
      metrics: [['Preparing', 'Preparing'], ['Ready', 'Ready for pickup']],
      signal: 'Orders ready or collected', positive: ['Ready', 'Collected'],
      action: 'Simulate an order', prefix: 'DK', sample: ['Takeaway · 2 items', 'New order'],
      rows: [['Takeaway · 3 items', 'Preparing'], ['Table for 4 · 7:30 pm', 'Reservation'], ['Takeaway · 1 item', 'Ready']],
      transitions: { 'New order': ['Preparing', 'Start prep'], Preparing: ['Ready', 'Mark ready'], Ready: ['Collected', 'Mark collected'], Reservation: ['Seated', 'Mark seated'] }
    },
    {
      slug: 'hospital', name: 'Hospital Management', dashboard: 'Front desk and OPD', column: 'Visit',
      steps: [
        ['Request an appointment', 'A patient chooses an OPD or lab service and receives a visit reference.'],
        ['Open the visit queue', 'Front desk staff see the scheduled visit and can check in the patient.'],
        ['Coordinate the next step', 'Staff use the visit status to see who’s waiting and who has completed their visit.']
      ],
      benefit: 'Help reception see the next visit and coordinate with the relevant department.',
      metrics: [['Scheduled', 'Scheduled'], ['Checked in', 'Checked in']],
      signal: 'Visits checked in or completed', positive: ['Checked in', 'Completed'],
      action: 'Simulate an appointment', prefix: 'OPD', sample: ['General consultation · 3:45 pm', 'Scheduled'],
      rows: [['General consultation · 10:00 am', 'Checked in'], ['Lab appointment · 11:00 am', 'Scheduled'], ['Follow-up · 2:30 pm', 'Completed']],
      transitions: { Scheduled: ['Checked in', 'Check in'], 'Checked in': ['Completed', 'Complete visit'] }
    },
    {
      slug: 'cars', name: 'India’s 4 Wheel', dashboard: 'Inventory and sales enquiries', column: 'Vehicle activity',
      steps: [
        ['Submit vehicle details', 'A seller enters the details of a car to start a valuation enquiry.'],
        ['Review the enquiry', 'The dealership sees new seller enquiries alongside the vehicles it has listed.'],
        ['Plan a follow-up', 'Sales staff review the request and record the next follow-up.']
      ],
      benefit: 'Give the sales team one place to review and follow up on seller enquiries.',
      metrics: [['New enquiry', 'New enquiries'], ['Listed', 'Listed vehicles']],
      signal: 'Enquiries under review or in follow-up', positive: ['Reviewing', 'Follow-up planned'],
      action: 'Simulate a valuation enquiry', prefix: 'CAR', sample: ['Compact hatchback · Valuation', 'New enquiry'],
      rows: [['Hatchback · Valuation', 'New enquiry'], ['Compact SUV · Inventory', 'Listed'], ['Sedan · Valuation', 'Reviewing']],
      transitions: { 'New enquiry': ['Reviewing', 'Review'], Reviewing: ['Follow-up planned', 'Plan follow-up'] }
    }
  ];

  const $ = id => document.getElementById(id);
  const studio = $('product-studio');
  const picker = studio.querySelector('.product-picker');
  const filter = $('product-status-filter');
  const tableBody = $('product-activity-rows');
  const feedback = $('product-activity-notice');
  const play = $('product-play');
  const simulate = $('product-simulate');
  const flow = $('product-flow-steps');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const entries = products.map(product => product.rows.map(([item, status], index) => ({
    item, status, ref: product.prefix + '-' + (101 + index)
  })));
  let active = 0;
  let step = -1;
  let playTimer = null;

  function renderActivity(newReference = '') {
    const product = products[active];
    const rows = entries[active];
    const metrics = $('product-metrics');
    metrics.replaceChildren();
    for (const [status, label] of [[null, 'Total records'], ...product.metrics]) {
      const tile = document.createElement('div');
      const value = document.createElement('b');
      value.textContent = status ? rows.filter(row => row.status === status).length : rows.length;
      tile.append(value, label);
      metrics.append(tile);
    }

    const count = rows.filter(row => product.positive.includes(row.status)).length;
    $('product-dash-signal-label').textContent = product.signal + ' · ' + count + ' of ' + rows.length + ' sample records';
    const bars = $('product-dash-signal-bars');
    bars.replaceChildren();
    const filled = Math.round(count / rows.length * 10);
    for (let index = 0; index < 10; index++) {
      const segment = document.createElement('span');
      segment.dataset.level = index < filled ? '3' : '0';
      bars.append(segment);
    }

    tableBody.replaceChildren();
    const filtered = rows.filter(row => !filter.value || row.status === filter.value);
    if (!filtered.length) {
      const empty = tableBody.insertRow().insertCell();
      empty.colSpan = 4;
      empty.textContent = 'No sample records match this status.';
      return;
    }
    for (const record of filtered) {
      const row = tableBody.insertRow();
      if (record.ref === newReference) row.dataset.new = '';
      for (const value of [record.ref, record.item, record.status]) row.insertCell().textContent = value;
      const action = row.insertCell();
      const next = product.transitions[record.status];
      if (!next) {
        action.textContent = '—';
        continue;
      }
      const button = document.createElement('button');
      button.className = 'uw-row-action';
      button.type = 'button';
      button.dataset.reference = record.ref;
      button.textContent = next[1];
      button.setAttribute('aria-label', next[1] + ' ' + record.ref);
      button.addEventListener('click', () => {
        record.status = next[0];
        renderActivity(record.ref);
        feedback.textContent = record.ref + ' updated to ' + record.status + '.';
        (tableBody.querySelector('[data-reference="' + record.ref + '"]') || filter).focus({ preventScroll: true });
      });
      action.append(button);
    }
  }

  function highlightStep(index) {
    step = index;
    for (const [position, item] of [...flow.children].entries()) {
      if (position === index) item.setAttribute('aria-current', 'step');
      else item.removeAttribute('aria-current');
    }
  }

  function stopPlayback(label) {
    window.clearTimeout(playTimer);
    playTimer = null;
    play.textContent = label || (reducedMotion.matches ? 'Next workflow step' : 'Play workflow');
  }

  function selectProduct(index) {
    active = index;
    const product = products[index];
    stopPlayback();
    for (const [position, button] of [...picker.children].entries()) {
      button.setAttribute('aria-pressed', String(position === index));
    }
    $('product-flow-title').textContent = product.name;
    $('product-dashboard-title').textContent = product.dashboard;
    $('product-activity-label').textContent = product.column;
    const benefit = document.createElement('b');
    benefit.textContent = 'How it helps';
    $('product-flow-benefit').replaceChildren(benefit, product.benefit);
    simulate.textContent = product.action;
    feedback.textContent = '';
    flow.replaceChildren();
    for (const [title, description] of product.steps) {
      const item = document.createElement('li');
      const text = document.createElement('span');
      const heading = document.createElement('b');
      heading.textContent = title;
      text.append(heading, description);
      item.append(text);
      flow.append(item);
    }
    highlightStep(-1);
    filter.replaceChildren(new Option('All statuses', ''));
    const statuses = new Set([
      ...product.rows.map(row => row[1]), product.sample[1], ...Object.values(product.transitions).map(next => next[0])
    ]);
    for (const status of statuses) filter.add(new Option(status, status));
    renderActivity();
  }

  for (const [index, product] of products.entries()) {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = product.name;
    button.addEventListener('click', () => selectProduct(index));
    picker.append(button);
    document.querySelector('[data-workflow-link="' + product.slug + '"]')?.addEventListener('click', () => {
      selectProduct(index);
      button.focus({ preventScroll: true });
    });
  }

  play.addEventListener('click', () => {
    if (reducedMotion.matches) {
      highlightStep((step + 1) % flow.children.length);
      return;
    }
    if (playTimer !== null) {
      stopPlayback();
      return;
    }
    play.textContent = 'Stop playback';
    function advance(index) {
      highlightStep(index);
      if (index + 1 < flow.children.length) {
        playTimer = window.setTimeout(() => advance(index + 1), 1000);
      } else {
        stopPlayback('Replay workflow');
      }
    }
    advance(0);
  });

  simulate.addEventListener('click', () => {
    const product = products[active];
    const rows = entries[active];
    const ref = product.prefix + '-' + (101 + rows.length);
    const [item, status] = product.sample;
    rows.unshift({ item, status, ref });
    filter.value = '';
    renderActivity(ref);
    feedback.textContent = 'Added ' + ref + ' to this sample dashboard.';
  });

  filter.addEventListener('change', () => {
    feedback.textContent = '';
    renderActivity();
  });
  reducedMotion.addEventListener('change', () => stopPlayback());

  if (!reducedMotion.matches && 'IntersectionObserver' in window) {
    const reveal = new IntersectionObserver(changes => {
      for (const change of changes) {
        if (!change.isIntersecting) continue;
        change.target.dataset.motion = '';
        reveal.unobserve(change.target);
      }
    }, { threshold: .22 });
    for (const card of document.querySelectorAll('.uw-card')) reveal.observe(card);
  }

  const requested = new URLSearchParams(window.location.search).get('product');
  selectProduct(Math.max(0, products.findIndex(product => product.slug === requested)));
  studio.hidden = false;
})();
