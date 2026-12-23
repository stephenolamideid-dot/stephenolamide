const site = require('../content/site.json');
const info = JSON.stringify({services: site.services.map(s => ({title: s.title, about: s.lede, includes: s.includes})), faqs: site.faqs, email: site.settings.email, whatsapp: site.settings.whatsapp});
module.exports = async (req, res) => {
  const m = req.body && req.body.messages;
  if (req.method !== 'POST' || !Array.isArray(m) || !m.length || m.length > 8 || JSON.stringify(m).length > 6000) return res.status(400).json({});
  if (!process.env.ANTHROPIC_API_KEY) return res.status(503).json({});
  const r = await fetch('https://api.anthropic.com/v1/messages', {method: 'POST', headers: {'x-api-key': process.env.ANTHROPIC_API_KEY, 'anthropic-version': '2023-06-01', 'content-type': 'application/json'},
    body: JSON.stringify({model: 'claude-haiku-5-5', max_tokens: 1000, messages: m,
      system: "You are the AI assistant on Stephen Olamide's book services website. Say you are an AI if asked. Answer briefly in simple English using only this information. Never invent prices, timelines or promises; for those, send the person to WhatsApp or email. Stay on books and these services. " + info})});
  const j = await r.json();
  const reply = (j.content || []).map(c => c.text || '').join('').trim();
  res.status(reply ? 200 : 502).json(reply ? {reply} : {});
};
