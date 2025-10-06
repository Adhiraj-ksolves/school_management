from odoo import api, models, fields
from odoo.odoo.exceptions import ValidationError


class Teacher(models.Model):
    _name = 'school.management.teacher'
    _description = 'School Teacher'

    name = fields.Char(string="Name")
    email = fields.Char(string="Email", required=True)
    password = fields.Char(string="Password", required=True)
    subject = fields.Char(string="Subject")
    phone_no = fields.Char(string="Phone Number")
    age = fields.Integer(string="Age")
    gender = fields.Selection([('male', 'Male'),('female', 'Female'),('others', 'Others')], string="Gender")
    male_count = fields.Integer(string="MALE COUNT", compute="_count_gender")
    female_count = fields.Integer(string="FEMALE COUNT", compute="_count_gender")
    state = fields.Selection([('active', 'Active'),('on_leave', 'On Leave'),('retired', 'Retired')], string="Status", default='active')

    student_ids = fields.Many2many('school.management.student', string="Students")
    user_id = fields.Many2one('res.users', string="Related User")
    subject_ids = fields.Many2many('school.management.subject', string="Subjects")


    @api.constrains('email')
    def _check_email(self):
        for rec in self:
            if rec.email and ('@' not in rec.email or '.com' not in rec.email):
                raise ValidationError("Email not correct")

    @api.model_create_multi
    def create(self, vals_list):
        teachers = super().create(vals_list) #list of dictionaries deta h
        for teacher, vals in zip(teachers, vals_list):
            if vals.get('email') and vals.get('password'):
                user = self.env['res.users'].create({
                    'name': vals.get('name'),
                    'login': vals.get('email'),
                    'email': vals.get('email'),
                    'password': vals.get('password'),
                })
                teacher.user_id = user.id
        return teachers

    def write(self, vals):
        # only_male = self.filtered(lambda x : x.gender == 'male')
        res = super(Teacher, self).write(vals)

        for teacher in self:
            if teacher.user_id:
                update_vals = {}
                if 'name' in vals:
                    update_vals['name'] = vals['name']
                if 'email' in vals:
                    update_vals['login'] = vals['email']
                    update_vals['email'] = vals['email']
                if 'password' in vals:
                    update_vals['password'] = vals['password']
                if update_vals:
                    user_id = teacher.user_id.sudo()
                    user_id.write(update_vals)
                    # user_id.write(update_vals)
        return res

    def unlink(self):
        for teacher in self:
            if teacher.user_id:
                teacher.user_id.unlink()
        return super().unlink()

    @api.depends('student_ids.gender')
    def _count_gender(self):
        for teacher in self:
            male_students = teacher.student_ids.filtered(lambda s: s.gender == 'male')
            female_students = teacher.student_ids.filtered(lambda s: s.gender == 'female')
            teacher.male_count = len(male_students)
            teacher.female_count = len(female_students)
