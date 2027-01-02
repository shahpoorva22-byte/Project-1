"""
pages/auth_page.py — Page 1: Premium Editorial Login & Sign Up Page.
"""

from flask import render_template_string, get_flashed_messages
from pages.layout import SHARED_CSS, PAW_SVG


def render_auth_page(active_mode="login"):
    flash_html = "".join(
        f'<div class="alert alert-{cat}">{msg}</div>'
        for cat, msg in get_flashed_messages(with_categories=True)
    )

    template = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Login &amp; Sign Up — PashuMitra Pet Care</title>
  {SHARED_CSS}
  <style>
    .auth-wrap {{ min-height: 100vh; display: grid; grid-template-columns: 1.12fr 1fr; }}
    .auth-left {{
      background: linear-gradient(150deg, #0A4646 0%, #0F5C5C 55%, #167A78 100%);
      color: #fff; padding: 40px 48px;
      display: flex; flex-direction: column; justify-content: space-between; gap: 24px;
      position: relative; overflow: hidden;
    }}
    .auth-left::before {{
      content: ""; position: absolute; right: -80px; bottom: -80px;
      width: 300px; height: 300px; border-radius: 50%;
      background: rgba(224,122,95,0.14); pointer-events: none;
    }}
    .left-brand {{ display: flex; align-items: center; gap: 12px; position: relative; }}
    .left-icon {{
      width: 46px; height: 46px; border-radius: 13px;
      background: var(--sage); color: var(--primary); display: grid; place-items: center;
      box-shadow: 0 8px 20px rgba(0,0,0,0.16);
    }}
    .auth-left h1 {{ font-size: clamp(1.9rem, 2.9vw, 2.55rem); line-height: 1.15; margin: 14px 0 12px; }}
    .auth-left p {{ color: rgba(255,255,255,0.86); font-size: 0.96rem; max-width: 500px; margin: 0; }}
    .badge-247 {{
      display: inline-flex; align-items: center; gap: 7px; padding: 6px 13px; border-radius: 999px;
      background: rgba(224,122,95,0.22); border: 1px solid rgba(255,217,206,0.45);
      color: #FFE4DC; font-size: 0.78rem; font-weight: 700;
    }}
    .hero-photo-card {{
      position: relative; max-width: 500px; border-radius: 18px; overflow: hidden;
      border: 1px solid rgba(255,255,255,0.2); box-shadow: 0 20px 44px rgba(0,0,0,0.24);
      margin-top: 20px;
    }}
    .hero-photo-card img {{ width: 100%; height: 225px; object-fit: cover; display: block; }}
    .float-stats {{
      display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px;
      background: rgba(10, 70, 70, 0.78); backdrop-filter: blur(10px);
      padding: 13px 16px; border-top: 1px solid rgba(255,255,255,0.16);
    }}
    .float-stats strong {{ display: block; font-size: 1.02rem; font-family: 'Plus Jakarta Sans', sans-serif; }}
    .float-stats span {{ font-size: 0.72rem; opacity: 0.8; }}

    .auth-right {{ display: grid; place-items: center; padding: 32px 24px; }}
    .auth-card {{
      width: 100%; max-width: 446px; background: #fff;
      border: 1px solid var(--border); border-radius: 20px; padding: 34px;
      box-shadow: 0 20px 50px rgba(15,92,92,0.09);
      animation: fadeUp 0.4s ease;
    }}
    .tabs {{
      display: grid; grid-template-columns: 1fr 1fr; gap: 6px;
      background: var(--canvas); border: 1px solid var(--border);
      border-radius: 12px; padding: 4px; margin: 20px 0 22px;
    }}
    .tab-btn {{
      border: none; background: transparent; color: var(--muted);
      padding: 10px; border-radius: 9px; font-weight: 700; cursor: pointer;
      transition: all 0.16s ease;
    }}
    .tab-btn.active {{
      background: var(--primary); color: #fff;
      box-shadow: 0 4px 12px rgba(15,92,92,0.2);
    }}
    .hidden {{ display: none; }}
    .demo-tip {{
      margin-top: 16px; padding: 11px 13px; background: var(--sage-soft);
      border: 1px solid #CEE3DF; border-radius: 11px; font-size: 0.8rem; color: var(--primary);
      display: flex; justify-content: space-between; align-items: center; gap: 8px;
    }}
    .pwd-row {{ position: relative; }}
    .pwd-row input {{ padding-right: 58px; }}
    .pwd-eye {{
      position: absolute; right: 10px; top: 50%; transform: translateY(-50%);
      border: none; background: none; color: var(--primary); font-weight: 700;
      font-size: 0.78rem; cursor: pointer;
    }}
    @media (max-width: 920px) {{
      .auth-wrap {{ grid-template-columns: 1fr; }}
      .auth-left {{ padding: 28px 22px; }}
      .hero-photo-card {{ display: none; }}
    }}
  </style>
</head>
<body>
  <main class="auth-wrap">
    <section class="auth-left">
      <div class="left-brand">
        <span class="left-icon">{PAW_SVG}</span>
        <div>
          <strong style="font-size:1.3rem; display:block;">PashuMitra Pet Care</strong>
          <small style="opacity:0.8;">Veterinary Clinic • Grooming • Boarding • Ahmedabad</small>
        </div>
      </div>

      <div>
        <span class="badge-247"><span class="pulse-dot"></span>24/7 Emergency Vet Care Available</span>
        <h1>Modern, loving care for every paw in Ahmedabad.</h1>
        <p>Manage appointments, grooming time, digital disease &amp; vaccine records, and emergency health checks — all from one beautiful dashboard.</p>

        <div class="hero-photo-card">
          <img src="https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=1000&q=85" alt="Happy dogs enjoying sunlit care">
          <div class="float-stats">
            <div><strong>3 Vets</strong><span>2 Consult Rooms</span></div>
            <div><strong>4 Groomers</strong><span>Senior Bay Care</span></div>
            <div><strong>12 Kennels</strong><span>8 Dog • 4 Cat</span></div>
          </div>
        </div>
      </div>

      <p style="font-size:0.82rem; opacity:0.78;">★ 4.9/5 Rated • Trusted by 150+ pet families every month</p>
    </section>

    <section class="auth-right">
      <div class="auth-card">
        <span class="pill pill-teal" style="margin-bottom:10px;">PetCare Portal</span>
        <h2 style="font-size:1.65rem;">Welcome back</h2>
        <p style="color:var(--muted); margin:4px 0 0; font-size:0.88rem;">Login or create a free family account to continue.</p>

        {flash_html}

        <div class="tabs" role="tablist">
          <button type="button" id="tab-login" class="tab-btn {'active' if active_mode=='login' else ''}" onclick="switchMode('login')">Login</button>
          <button type="button" id="tab-signup" class="tab-btn {'active' if active_mode=='signup' else ''}" onclick="switchMode('signup')">Sign Up</button>
        </div>

        <form id="form-login" method="POST" action="/login" class="{'hidden' if active_mode!='login' else ''}">
          <div style="margin-bottom:14px;">
            <label class="flabel" for="login-email">Email Address</label>
            <input id="login-email" type="email" name="email" placeholder="you@gmail.com" required>
          </div>
          <div style="margin-bottom:18px;">
            <label class="flabel" for="login-pwd">Password</label>
            <div class="pwd-row">
              <input id="login-pwd" type="password" name="password" placeholder="Enter your password" required>
              <button type="button" class="pwd-eye" onclick="togglePwd('login-pwd', this)">Show</button>
            </div>
          </div>
          <button type="submit" class="btn btn-accent" style="width:100%; padding:12px; font-size:0.95rem;">
            Login to Dashboard →
          </button>

          <div class="demo-tip" style="flex-direction:column; align-items:stretch; gap:8px;">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
              <span><strong>Doctor / Admin Panel:</strong> doctor@pashumitra.care / doctor123</span>
              <button type="button" class="btn btn-outline btn-sm" onclick="fillDoctor()">Fill Doctor</button>
            </div>
            <small style="color:var(--muted);">Pet Parents: click <strong>Sign Up</strong> tab to register your own real account (starts with 0 records!).</small>
          </div>
        </form>

        <form id="form-signup" method="POST" action="/signup" class="{'hidden' if active_mode!='signup' else ''}">
          <div style="margin-bottom:12px;">
            <label class="flabel">Full Name</label>
            <input type="text" name="full_name" placeholder="e.g. Aarav Joshi" required>
          </div>
          <div style="margin-bottom:12px;">
            <label class="flabel">Email Address</label>
            <input type="email" name="email" placeholder="you@gmail.com" required>
          </div>
          <div style="margin-bottom:12px;">
            <label class="flabel">Mobile Number</label>
            <input type="tel" name="phone" placeholder="9876543210" required>
          </div>
          <div style="margin-bottom:18px;">
            <label class="flabel">Create Password</label>
            <div class="pwd-row">
              <input id="signup-pwd" type="password" name="password" minlength="6" placeholder="Minimum 6 characters" required>
              <button type="button" class="pwd-eye" onclick="togglePwd('signup-pwd', this)">Show</button>
            </div>
          </div>
          <button type="submit" class="btn btn-primary" style="width:100%; padding:12px; font-size:0.95rem;">
            Create Family Account →
          </button>
        </form>
      </div>
    </section>
  </main>

  <script>
    function switchMode(mode) {{
      document.getElementById('tab-login').classList.toggle('active', mode === 'login');
      document.getElementById('tab-signup').classList.toggle('active', mode === 'signup');
      document.getElementById('form-login').classList.toggle('hidden', mode !== 'login');
      document.getElementById('form-signup').classList.toggle('hidden', mode !== 'signup');
    }}
    function togglePwd(id, btn) {{
      const inp = document.getElementById(id);
      const show = inp.type === 'password';
      inp.type = show ? 'text' : 'password';
      btn.textContent = show ? 'Hide' : 'Show';
    }}
    function fillDoctor() {{
      document.getElementById('login-email').value = 'doctor@pashumitra.care';
      document.getElementById('login-pwd').value = 'doctor123';
    }}
  </script>
</body>
</html>"""
    return render_template_string(template)
