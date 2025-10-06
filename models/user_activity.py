from odoo import models, fields

class UserActivity(models.Model):
    _name = 'user.activity'
    _description = 'User Login Info'

    email = fields.Char(string='Email')
    password = fields.Char(string='Password')
