from odoo import api,fields, models
from datetime import timedelta

from odoo.exceptions import UserError


class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'List of property offers'
    _order = 'price desc'

    price = fields.Float(string='Price')
    status = fields.Selection([
        ('accepted', 'Accepted'),
        ('refused', 'Refused'),
    ] , copy=False, string='Status')
    partner_id = fields.Many2one("res.partner", required=True, string='Partner')
    property_id = fields.Many2one('estate.property', required=True, string='Property')
    validity = fields.Integer(default=7, string='Validity (days)')
    date_deadline = fields.Date(compute='_compute_deadline',inverse='_inverse_deadline',string='Deadline')

    #SQL constraints
    _check_offer_price = models.Constraint(
        'CHECK (price > 0)',
        'The offer price must be greater than 0'
    )

    @api.depends('create_date', 'validity')
    def _compute_deadline(self):
        for record in self:
            start_date = (
                record.create_date.date()
                if record.create_date
                else fields.Date.today()
            )
            record.date_deadline = start_date + timedelta(days=record.validity)


    def _inverse_deadline(self):
        for record in self:
            if record.date_deadline:
                start_date = (
                    record.create_date.date()
                    if record.create_date
                    else fields.Date.today()
                )
                record.validity = (record.date_deadline - start_date).days

    def action_accept(self):
        self.ensure_one()
        if self.status == 'refused':
            raise UserError('A refused price cannot be accepted!')

        accepted_offers = self.property_id.offer_ids.filtered(
            lambda offer: offer.status == 'accepted' and offer != self)
        if accepted_offers:
            raise UserError('There has already been an accepted offer!')
        self.status = 'accepted'
        self.property_id.write({
            'buyer_id': self.partner_id.id,
            'selling_price': self.price,
            'state': 'offer_accepted'})
        return True

    def action_refuse(self):
        self.ensure_one()
        if self.status == 'accepted':
            raise UserError('An accepted price cannot be refused!')
        self.status = 'refused'
        return True

    @api.model_create_multi
    def create(self, vals_list):
        offers = super().create(vals_list)
        for offer in offers:
            if offer.property_id.state == 'new':
                offer.property_id.state = 'offer_received'
        return offers