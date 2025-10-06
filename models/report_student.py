# from odoo import models, fields, api
#
# class ReportStudent(models.AbstractModel):
#     _name = 'report.school.management.report_student'
#     _description = 'Student Report'
#
#     @api.model
#     def _get_report_values(self, docids, data=None):
#         docs = self.env['school.management.student'].browse(docids)
#
#         return {
#             'doc_ids':docids,
#             'doc_model':'school.management.student',
#             'docs':docs
#
#         }