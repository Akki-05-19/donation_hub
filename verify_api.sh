#!/bin/bash
BASE_URL="http://localhost:5001/api"
echo "--- Checking Health ---"
curl -s "$BASE_URL/health"
echo ""

echo -e "\n--- Logging in (Admin) ---"
LOGIN_RES=$(curl -s -X POST -H "Content-Type: application/json" -d '{"email":"admin@demo.com","password":"demo123"}' "$BASE_URL/auth/login")
echo "Response: $LOGIN_RES"

# Extract token using python
TOKEN=$(echo "$LOGIN_RES" | python3 -c "import sys, json; print(json.load(sys.stdin).get('token', ''))")

echo -e "\n--- Getting Organizations ---"
ORG_RES=$(curl -s "$BASE_URL/organizations/")
echo "$ORG_RES"
ORG_ID=$(echo "$ORG_RES" | python3 -c "import sys, json; data=json.load(sys.stdin); print(data['organizations'][0]['id'] if data.get('organizations') else '')")
echo "Selected Org ID: $ORG_ID"
echo ""

echo -e "\n--- Getting Orphans ---"
curl -s "$BASE_URL/orphans/"
echo ""

echo -e "\n--- Logging in (Donor) ---"
DONOR_RES=$(curl -s -X POST -H "Content-Type: application/json" -d '{"email":"donor@demo.com","password":"demo123"}' "$BASE_URL/auth/login")
echo "Response: $DONOR_RES"
DONOR_TOKEN=$(echo "$DONOR_RES" | python3 -c "import sys, json; print(json.load(sys.stdin).get('token', ''))")

if [ -z "$DONOR_TOKEN" ]; then
    echo "Failed to get donor token"
elif [ -z "$ORG_ID" ]; then
    echo "Failed to get organization ID"
else
    echo -e "\n--- Creating Donation ---"
    curl -s -X POST -H "Content-Type: application/json" -H "Authorization: Bearer $DONOR_TOKEN" -d "{\"org_id\":$ORG_ID,\"type\":\"monetary\",\"amount\":100,\"currency\":\"USD\"}" "$BASE_URL/donations/"
    echo ""
fi
