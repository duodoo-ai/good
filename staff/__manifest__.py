# Copyright 2016 上海开阖软件有限公司 (http://www.osbzr.com)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
{
    'name': "GoodERP HR模块",
    'author': "开阖软件",
    'website': "http://www.osbzr.com",
    'category': 'gooderp',
    "description":
    '''
                            该模块实现了 GoodERP 中人力资源的功能。
    ''',
    'version': '18.0',
    "license": "AGPL-3",
    'depends': ['finance'],
    'demo': [
        'tests/staff_demo.xml'
    ],
    'data': [
        'security/ir.model.access.csv',
        'security/groups.xml',
        'security/rules.xml',
        'views/staff.xml',
        'views/leave.xml',
        'data/mail_data.xml',
        'data/export_data.xml',
    ],
}
