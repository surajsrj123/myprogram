my_payload={
  "resourceType": "Patient",
  "id": "example-patient-001",
  "identifier": [
    {
      "use": "usual",
      "type": {
        "coding": [
          {
            "system": "http://terminology.hl7.org/CodeSystem/v2-0203",
            "code": "MR",
            "display": "Medical Record Number"
          }
        ]
      },
      "system": "http://hospital.smarthealth.org/patients",
      "value": "MRN123456"
    }
  ],
  "name": [
    {
      "use": "official",
      "family": "Patil",
      "given": ["Suraj"]
    }
  ],
  "gender": "male",
  "birthDate": "1995-08-15",
  "address": [
    {
      "use": "home",
      "line": ["Flat 101, Sai Residency"],
      "city": "Mumbai",
      "state": "Maharashtra",
      "postalCode": "400001",
      "country": "India"
    }
  ],
  "telecom": [
    {
      "system": "phone",
      "value": "+91-9876543210",
      "use": "mobile"
    },
    {
      "system": "email",
      "value": "suraj.patil@example.com",
      "use": "home"
    }
  ],
  "maritalStatus": {
    "coding": [
      {
        "system": "http://terminology.hl7.org/CodeSystem/v3-MaritalStatus",
        "code": "S",
        "display": "Single"
      }
    ]
  }
}

print(my_payload.keys())
# print(my_payload.values())
# print(my_payload["name"])
# print(my_payload["identifier"])
print(my_payload["resourceType"])