from odoo import fields, models

class EstatePropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'List of property types'
    _order = 'sequence, name'

    name = fields.Char(required=True)
    property_ids = fields.One2many('estate.property', 'property_type_id', string='Properties')
    sequence = fields.Integer(string='Sequence', default=10)
    #SQL constraints
    _check_property_type_name = models.Constraint(
        'Unique(name)',
        'The property type name must be unique',
    )