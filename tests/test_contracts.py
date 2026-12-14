"""Check the published configuration and event contracts, without AWS."""
import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))

class ContractTests(unittest.TestCase):
    def setUp(self):
        self.schema = read('config/schema.json')
        self.validator = Draft202012Validator(self.schema)
        self.config = read('profiles/starter.json')

    def test_all_profile_contracts(self):
        Draft202012Validator.check_schema(self.schema)
        for profile in ('starter', 'professional', 'enterprise'):
            self.validator.validate(read(f'profiles/{profile}.json'))

    def test_isolation_cannot_be_disabled(self):
        self.config['tenant_isolation'] = False
        self.assertFalse(self.validator.is_valid(self.config))

    def test_authorization_cannot_be_disabled(self):
        self.config['authorization_enabled'] = False
        self.assertFalse(self.validator.is_valid(self.config))

    def test_development_cannot_enable_deployment(self):
        self.config['deployment_enabled'] = True
        self.assertFalse(self.validator.is_valid(self.config))

    def test_unknown_parameters_rejected(self):
        self.config['shell_command'] = 'echo unexpected'
        self.assertFalse(self.validator.is_valid(self.config))

    def test_starter_event_dependency(self):
        self.config['events_enabled'] = True
        self.assertFalse(self.validator.is_valid(self.config))

    def test_bounds(self):
        for field, value in [('memory_mb', 127), ('timeout_seconds', 31), ('reserved_concurrency', 0)]:
            with self.subTest(field=field):
                config = copy.deepcopy(self.config)
                config[field] = value
                self.assertFalse(self.validator.is_valid(config))

    def test_event_contract(self):
        schema = read('contracts/job-event.schema.json')
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        event = {'schema_version': 1, 'event_id': '2a1de970-a32d-4b35-8e15-02bc36907660',
                 'tenant_id': '979c799d-0a97-42ba-8b75-8e40f4bdc58f',
                 'job_id': '0cd420fe-abac-4f77-890a-8bf1d2096f77', 'actor_sub': 'test-subject',
                 'event_type': 'workspace.job.requested', 'created_at': '2026-12-05T12:00:00Z'}
        validator.validate(event)
        event['tenant_id'] = 'invalid'
        self.assertFalse(validator.is_valid(event))
        del event['tenant_id']
        self.assertFalse(validator.is_valid(event))

if __name__ == '__main__':
    unittest.main()
