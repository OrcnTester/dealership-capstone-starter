import React, { useState } from "react";

export default function Register() {
  const [form, setForm] = useState({
    username: "",
    first_name: "",
    last_name: "",
    email: "",
    password: "",
  });

  function onChange(e) {
    setForm((p) => ({ ...p, [e.target.name]: e.target.value }));
  }

  function onSubmit(e) {
    e.preventDefault();
    // TODO: Wire this to your backend register endpoint.
    alert("TODO: Implement register. Current values: " + JSON.stringify(form, null, 2));
  }

  return (
    <div style={{ maxWidth: 520 }}>
      <h2>Sign up</h2>
      <form onSubmit={onSubmit} style={{ display: "grid", gap: 10 }}>
        <input name="username" value={form.username} onChange={onChange} placeholder="Username" />
        <input name="first_name" value={form.first_name} onChange={onChange} placeholder="First Name" />
        <input name="last_name" value={form.last_name} onChange={onChange} placeholder="Last Name" />
        <input name="email" value={form.email} onChange={onChange} placeholder="Email" />
        <input name="password" type="password" value={form.password} onChange={onChange} placeholder="Password" />
        <button type="submit">Register</button>
      </form>
    </div>
  );
}
