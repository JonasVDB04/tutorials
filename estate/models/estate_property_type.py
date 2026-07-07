from odoo import api,fields, models

class EstatePropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'List of property types'
    _order = 'sequence, name'

    name = fields.Char(required=True)
    property_ids = fields.One2many('estate.property', 'property_type_id', string='Properties')
    sequence = fields.Integer(string='Sequence', default=10)
    offer_ids = fields.One2many('estate.property.offer', 'property_type_id', string='Offers')
    offer_count = fields.Integer(string='Offer Count', compute='_count_offers')
    #SQL constraints
    _check_property_type_name = models.Constraint(
        'UNIQUE(name)',
        'The property type name must be unique',
    )

    @api.depends('offer_ids')
    def _count_offers(self):
        for record in self:
            record.offer_count = len(record.offer_ids)
