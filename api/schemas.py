from marshmallow import Schema, fields

class MathOperatioRequestSchema(Schema):
    value1 = fields.Float(required=True)
    value2 = fields.Float(required=True)
    operator = fields.Str(required=True)

class RandomizerQueryArgs(Schema):
    range_start = fields.Integer(required=False, load_default=0)
    range_end = fields.Integer(required=False, load_default=1000)
    type = fields.Str(required=False, load_default="numeric")
