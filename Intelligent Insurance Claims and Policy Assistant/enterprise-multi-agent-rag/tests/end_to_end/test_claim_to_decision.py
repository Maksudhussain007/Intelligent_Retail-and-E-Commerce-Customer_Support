"""End-to-end API integration test: auth -> policy -> claim -> analyze -> adjuster decision -> audit log."""

def test_end_to_end_claim_to_decision_via_api(client):
    r_adm = client.post(
        "/api/v1/auth/register",
        json={"email": "admin@t.com", "password": "Password123!", "full_name": "Admin", "tenant_slug": "t-e2e", "role": "admin"},
    )
    assert r_adm.status_code == 200
    adm_tok = r_adm.json()["access_token"]

    r_adj = client.post(
        "/api/v1/auth/register",
        json={"email": "adj@t.com", "password": "Password123!", "full_name": "Adjuster", "tenant_slug": "t-e2e", "role": "claims_adjuster"},
    )
    adj_tok = r_adj.json()["access_token"]

    r_cust = client.post(
        "/api/v1/auth/register",
        json={"email": "cust@t.com", "password": "Password123!", "full_name": "Cust", "tenant_slug": "t-e2e", "role": "customer"},
    )
    cust_tok = r_cust.json()["access_token"]
    cust_id = r_cust.json()["user_id"]

    pol = client.post(
        "/api/v1/policies",
        headers={"Authorization": f"Bearer {adm_tok}"},
        json={
            "policy_number": "AUTO-E2E-1",
            "policy_type": "auto",
            "insurer_name": "Acme",
            "effective_date": "2026-01-01",
            "expiry_date": "2026-12-31",
            "coverage_limit": 50000.0,
            "deductible": 500.0,
            "owner_user_id": cust_id,
        },
    )
    assert pol.status_code == 200
    pol_id = pol.json()["id"]

    claim = client.post(
        "/api/v1/claims",
        headers={"Authorization": f"Bearer {cust_tok}"},
        json={
            "policy_id": pol_id,
            "claim_type": "auto_accident",
            "incident_date": "2026-06-01",
            "reported_date": "2026-06-02",
            "incident_description": "Highway rear-end collision",
            "claimed_amount": 4000.0,
        },
    )
    assert claim.status_code == 200
    claim_id = claim.json()["id"]

    # Customer cannot make adjuster decision
    forbidden = client.post(
        f"/api/v1/claims/{claim_id}/decision",
        headers={"Authorization": f"Bearer {cust_tok}"},
        json={"decision": "approve", "approved_amount": 3500.0, "rationale": "Self approve"},
    )
    assert forbidden.status_code == 403

    # Analyze claim
    an = client.post(f"/api/v1/claims/{claim_id}/analyze", headers={"Authorization": f"Bearer {adj_tok}"})
    assert an.status_code == 200
    assert an.json()["eligibility"]["payout"]["estimated_payout"] == 3500.0
    assert len(an.json()["checklist"]["missing_required"]) > 0

    # Adjuster approves
    dec = client.post(
        f"/api/v1/claims/{claim_id}/decision",
        headers={"Authorization": f"Bearer {adj_tok}"},
        json={"decision": "approve", "approved_amount": 3500.0, "rationale": "Verified collision claim."},
    )
    assert dec.status_code == 200

    # Audit logs recorded
    logs = client.get("/api/v1/admin/audit-logs", headers={"Authorization": f"Bearer {adm_tok}"})
    assert logs.status_code == 200
    assert any(l["action"] == "adjuster_decision" for l in logs.json())
