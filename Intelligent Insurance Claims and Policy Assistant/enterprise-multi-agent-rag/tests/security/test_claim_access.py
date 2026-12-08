"""Security tests: cross-tenant and cross-customer claim & policy access."""

import pytest

from src.core.exceptions import AuthorizationError, TenantIsolationError
from src.security.authorization import authorize_claim_access, authorize_policy_access
from src.security.tenant_isolation import assert_same_tenant


def test_cross_tenant_blocked():
    with pytest.raises(TenantIsolationError):
        assert_same_tenant("tenant_a", "tenant_b", "policy")


def test_customer_cannot_access_other_customer_policy_or_claim():
    with pytest.raises(AuthorizationError):
        authorize_policy_access("cust_1", "customer", "t1", "t1", "cust_2")
    with pytest.raises(AuthorizationError):
        authorize_claim_access("cust_1", "customer", "t1", "t1", "cust_2")
