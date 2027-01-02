"""
pages/pet_record.py — Page 6: Elevated Digital Pet Health & Disease Record Cards.
"""

from pages.layout import render_page


def render_pet_record_page(pets):
    cards = ""
    for p in pets:
        has_dis = p["has_disease"].lower() == "yes"
        avatar_bg = "linear-gradient(135deg,#DC2626,#B91C1C)" if has_dis else "linear-gradient(135deg,#0F5C5C,#1A8580)"
        dis_badge = (
            '<span class="pill pill-danger">Disease: YES</span>'
            if has_dis
            else '<span class="pill pill-ok">Healthy (No Disease)</span>'
        )
        allergy_badge = (
            f'<span class="pill pill-warn">Allergy: {p["allergies"]}</span>'
            if p["allergies"] and p["allergies"].lower() != "none"
            else '<span class="pill pill-teal">No Allergies</span>'
        )
        cards += f"""
        <div class="card card-hover" style="border-top:4px solid {'var(--danger)' if has_dis else 'var(--ok)'};">
          <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:12px; flex-wrap:wrap;">
            <div style="display:flex; gap:14px; align-items:center;">
              <div style="width:52px;height:52px;border-radius:14px;background:{avatar_bg};color:#fff;display:grid;place-items:center;font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:1.35rem;flex-shrink:0;box-shadow:0 6px 14px rgba(15,92,92,0.18);">
                {p['name'][0].upper()}
              </div>
              <div>
                <h3 style="font-size:1.2rem;">{p['name']} <small style="color:var(--muted); font-weight:500;">({p['species']} • {p['breed']})</small></h3>
                <div style="display:flex; gap:6px; flex-wrap:wrap; margin-top:6px;">
                  {dis_badge}
                  {allergy_badge}
                  <span class="pill pill-teal">{p['age_label'] or 'Age N/A'} • {p['weight_kg']} kg</span>
                  <span class="pill pill-accent">{p['temperament']}</span>
                </div>
              </div>
            </div>
            <form method="POST" action="/pet-record/{p['id']}/delete" class="no-print" style="margin:0;">
              <button class="btn btn-danger-soft btn-sm">Delete</button>
            </form>
          </div>

          <div style="margin-top:14px; padding:12px 14px; border-radius:11px; background:{'#FEF2F2' if has_dis else '#ECFDF5'}; border:1px solid {'#FECACA' if has_dis else '#BBF7D0'}; font-size:0.87rem;">
            <strong style="color:{'var(--danger)' if has_dis else 'var(--ok)'};">Disease Status (કોઈ બીમારી છે કે નહીં?):</strong>
            {p['disease_details'] or 'Healthy — no disease'}
          </div>

          <div style="display:grid; grid-template-columns:repeat(2,1fr); gap:10px; margin-top:12px; font-size:0.84rem; color:var(--muted);">
            <div style="background:var(--canvas); padding:9px 12px; border-radius:9px;">
              <strong style="color:var(--ink); display:block; font-size:0.75rem;">Next Vaccine</strong>
              {p['next_vaccine'] or 'Not scheduled'}
            </div>
            <div style="background:var(--canvas); padding:9px 12px; border-radius:9px;">
              <strong style="color:var(--ink); display:block; font-size:0.75rem;">Vet Notes / Medicines</strong>
              {p['vet_notes'] or '—'}
            </div>
          </div>
        </div>"""

    body = f"""
    <div class="page-banner">
      <div>
        <span class="pill" style="background:rgba(255,255,255,0.18); color:#fff; margin-bottom:8px;">Digital Health Cards</span>
        <h1>Pet Health &amp; Disease Records</h1>
        <p>Check instantly whether any pet has a disease, allergy, active medicine, or upcoming booster vaccine.</p>
      </div>
      <button onclick="window.print()" class="btn btn-outline no-print" style="background:#fff;">Print Health Cards</button>
    </div>

    <div class="split">
      <div>
        {cards or '<div class="card"><p style="color:var(--muted);">No pet records added yet. Add your first pet on the right!</p></div>'}
      </div>

      <div class="card no-print">
        <div class="card-title"><span>+ Add New Pet Record</span></div>
        <form method="POST" action="/pet-record" class="form-grid">
          <div><label class="flabel">Pet Name</label><input type="text" name="name" placeholder="e.g. Milo" required></div>
          <div>
            <label class="flabel">Species</label>
            <select name="species"><option>Dog</option><option>Cat</option></select>
          </div>
          <div><label class="flabel">Breed</label><input type="text" name="breed" placeholder="Indie / Labrador" required></div>
          <div><label class="flabel">Age</label><input type="text" name="age_label" placeholder="e.g. 2 yrs"></div>
          <div><label class="flabel">Weight (kg)</label><input type="number" step="0.1" name="weight_kg" value="0"></div>
          <div>
            <label class="flabel">Temperament</label>
            <select name="temperament">
              <option>Friendly</option>
              <option>Shy</option>
              <option>Anxious</option>
              <option>Reactive</option>
            </select>
          </div>
          <div class="full">
            <label class="flabel">Does the pet have any disease? (બીમારી છે કે નહીં?)</label>
            <select name="has_disease">
              <option value="No">No — Healthy (કોઈ બીમારી નથી)</option>
              <option value="Yes">Yes — Has Disease / Under Treatment (હા, બીમારી છે)</option>
            </select>
          </div>
          <div class="full">
            <label class="flabel">Disease Details</label>
            <input type="text" name="disease_details" placeholder="Healthy OR e.g. Skin allergy, fever, tick infection">
          </div>
          <div class="full"><label class="flabel">Allergies</label><input type="text" name="allergies" value="None"></div>
          <div class="full"><label class="flabel">Next Vaccine Due</label><input type="text" name="next_vaccine" placeholder="e.g. Rabies Booster — Jan 2027"></div>
          <div class="full"><label class="flabel">Vet Notes / Medicines</label><textarea name="vet_notes" placeholder="Current medicine, diet note..."></textarea></div>
          <div class="full"><button type="submit" class="btn btn-primary" style="width:100%; padding:11px;">Save Pet Record →</button></div>
        </form>
      </div>
    </div>
    """
    return render_page("pet_record", "Pet Record", body)
