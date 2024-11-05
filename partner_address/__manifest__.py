# Copyright 2016 上海开阖软件有限公司 (http://www.osbzr.com)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    'name': "GoodERP 联系人地址模块",
    'author': "上海开阖软件有限公司",
    'category': 'gooderp',
    'license': 'AGPL-3',
    'version': '18.1',
    'depends': ['core'],
    "description":
    '''
该模块实现了 GoodERP 中 业务伙伴地址选择 的功能。

包含了中国的各个省及各个城市、县；
实现了选择省过滤出城市，选择城市过滤出县，选择城市不属于省改变省等业务。
    ''',
    'data': [
        'data/base_data.xml',
        'data/all.city.csv',
        'data/all.county.csv',
        'views/partner_address.xml',
        'security/ir.model.access.csv'
    ],
}
