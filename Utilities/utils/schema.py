from jsonschema import validate
from jsonschema.exceptions import ValidationError

def assert_json_schema(instance: dict, schema: dict):
    try:
        validate(instance=instance, schema=schema)
    except ValidationError as e:
        raise AssertionError(
            f"Schema validation failed: {e.message}\n"
            f"Path: {'/'.join(map(str, e.path))}\n"
            f"SchemaPath: {'/'.join(map(str, e.schema_path))}"
        )
