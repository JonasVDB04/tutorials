from odoo import fields, models

class EstatePropertyTag(models.Model):
    _name = 'estate.property.tag'
    _description = 'List of property tags'
    _order = 'name'

    name = fields.Char(required=True)
    color = fields.Integer(string='Color')

    #SQL constraints
    _check_property_tag_name = models.Constraint(
        'UNIQUE(name)',
        'This tag name must be unique',
    )
