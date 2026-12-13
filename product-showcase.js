(() => {
  const showcaseProducts = [
    { slug: 'bookings', name: 'WhatsApp Bookings', screen: 'Appointment schedule' },
    { slug: 'labbook', name: 'LabBook', screen: 'Lab test booking' },
    { slug: 'restaurant', name: 'Dumvaya Kitchen', screen: 'Kitchen order board' },
    { slug: 'hospital', name: 'Hospital Management', screen: 'Hospital operations' },
    { slug: 'cars', name: 'India’s 4 Wheel', screen: 'Marketplace dashboard' }
  ];
  
  const workflows = [
    { steps: ['A customer picks an available appointment from your booking link.', 'The appointment appears on your schedule and the customer receives a WhatsApp confirmation.', 'Your team can follow up and handle changes from a single list.'], benefit: 'Spend less time answering calls about available slots and checking separate message threads.', type: 'Appointment', action: 'Simulate a booking', prefix: 'BK', sample: 'Consultation · 3:30 pm', rows: [['Consultation · 10:30 am', 'Confirmed'], ['Follow-up · 11:15 am', 'Pending'], ['Consultation · 2:00 pm', 'Cancelled']], newStatus: 'Confirmed' },
    { steps: ['A patient selects a test and an available time slot.', 'LabBook adds it to the lab dashboard and sends the confirmation details on WhatsApp.', 'Staff check their upcoming bookings and slot capacity before the patient arrives.'], benefit: 'Help staff plan today’s visits and reduce back-and-forth about test availability.', type: 'Test booking', action: 'Simulate a test booking', prefix: 'LB', sample: 'Blood count · 3:00 pm', rows: [['Thyroid profile · 10:30 am', 'Confirmed'], ['Blood count · 11:00 am', 'Confirmed'], ['Lipid profile · 2:00 pm', 'Awaiting visit']], newStatus: 'Confirmed' },
    { steps: ['A guest opens your menu and places a demo order or asks to reserve a table.', 'The restaurant team sees the order or reservation in its owner workspace.', 'Staff can track what needs preparation and which tables are due to arrive.'], benefit: 'Give the kitchen and front desk one place to check incoming orders and table requests.', type: 'Order or reservation', action: 'Simulate an order', prefix: 'DK', sample: 'Takeaway order · 2 items', rows: [['Takeaway order · 3 items', 'Preparing'], ['Table for 4 · 7:30 pm', 'New'], ['Takeaway order · 1 item', 'Ready']], newStatus: 'New' },
    { steps: ['A patient chooses a doctor or lab service and submits an appointment request.', 'The front desk sees the new visit with its reference in the operations dashboard.', 'Staff can coordinate appointment queues and review the relevant OPD, billing, pharmacy or bed workspace.'], benefit: 'Help the front desk see new visits and pending work in one place.', type: 'Visit', action: 'Simulate an appointment', prefix: 'OPD', sample: 'General consultation · 3:45 pm', rows: [['General consultation · 10:00 am', 'Checked in'], ['Lab appointment · 11:00 am', 'Scheduled'], ['Follow-up · 2:30 pm', 'Completed']], newStatus: 'Scheduled' },
    { steps: ['A customer browses listings or submits their vehicle details for a valuation.', 'The valuation enquiry appears in the dealership workspace.', 'The dealership can review the enquiry alongside its listings and plan a follow-up.'], benefit: 'Give your sales team one queue for seller enquiries and make it easier to follow up.', type: 'Marketplace activity', action: 'Simulate a valuation enquiry', prefix: 'CAR', sample: 'Compact hatchback · Valuation', rows: [['Hatchback · Valuation', 'New'], ['Compact SUV · Listing', 'Listed'], ['Sedan · Valuation', 'Reviewing']], newStatus: 'New' }
  ].map(workflow => ({
    ...workflow,
    entries: workflow.rows.map(([item, status], index) => ({ item, status, ref: workflow.prefix + '-' + (101 + index) }))
  }));

  const workspace = document.getElementById('product-workflows');
  const picker = workspace.querySelector('.product-picker');
  const filter = document.getElementById('product-status-filter');
  const activity = document.getElementById('product-activity-rows');
  const simulator = document.getElementById('product-simulate');
  const metrics = document.getElementById('product-metrics');
  const notice = document.getElementById('product-activity-notice');
  const steps = document.getElementById('product-flow-steps');
  const service = document.getElementById('service');
  let current = 0;

  function renderActivity() {
    const { entries } = workflows[current];
    const statuses = [...new Set(entries.map(entry => entry.status))];
    const counts = [
      ['Total entries', entries.length],
      ...statuses.slice(0, 2).map(status => [status, entries.filter(entry => entry.status === status).length])
    ];
    metrics.replaceChildren();
    for (const [label, count] of counts) {
      const item = document.createElement('div');
      const value = document.createElement('strong');
      value.textContent = count;
      item.append(value, label);
      metrics.append(item);
    }
    activity.replaceChildren();
    for (const { ref, item, status } of entries) {
      if (filter.value && status !== filter.value) continue;
      const row = activity.insertRow();
      for (const value of [ref, item, status]) row.insertCell().textContent = value;
    }
  }

  function showWorkflow(index) {
    current = index;
    const workflow = workflows[index];
    const product = showcaseProducts[index];
    for (const [buttonIndex, button] of [...picker.children].entries()) {
      button.setAttribute('aria-pressed', String(buttonIndex === index));
    }
    document.getElementById('product-flow-title').textContent = product.name;
    document.getElementById('product-dashboard-title').textContent = product.screen;
    document.getElementById('product-flow-benefit').textContent = workflow.benefit;
    document.getElementById('product-activity-label').textContent = workflow.type;
    simulator.textContent = workflow.action;
    notice.textContent = '';
    steps.replaceChildren();
    for (const step of workflow.steps) {
      const item = document.createElement('li');
      item.textContent = step;
      steps.append(item);
    }
    filter.replaceChildren(new Option('All statuses', ''));
    for (const status of new Set(workflow.entries.map(entry => entry.status))) {
      filter.add(new Option(status, status));
    }
    renderActivity();
  }

  for (const [index, product] of showcaseProducts.entries()) {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = product.name;
    button.addEventListener('click', () => showWorkflow(index));
    picker.append(button);
    document.querySelector(`[data-workflow-link="${product.slug}"]`).addEventListener('click', () => {
      showWorkflow(index);
      button.focus({ preventScroll: true });
    });
  }

  for (const link of document.querySelectorAll('[data-enquiry]')) {
    link.addEventListener('click', () => {
      service.value = link.dataset.enquiry;
      document.getElementById('form-success').hidden = true;
      document.getElementById('name').focus({ preventScroll: true });
    });
  }

  filter.addEventListener('change', renderActivity);
  simulator.addEventListener('click', () => {
    const workflow = workflows[current];
    const ref = workflow.prefix + '-' + (101 + workflow.entries.length);
    workflow.entries.unshift({ ref, item: workflow.sample, status: workflow.newStatus });
    filter.value = '';
    renderActivity();
    notice.textContent = 'Added ' + ref + ' to this sample dashboard.';
  });

  showWorkflow(0);
  workspace.hidden = false;
})();
