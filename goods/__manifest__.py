# Copyright 2016 上海开阖软件有限公司 (http://www.osbzr.com)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "GoodERP商品管理",
    "version": '18.1',
    "author": '上海开阖软件有限公司',
    "website": "http://www.gooderp.org",
    "category": "gooderp",
    "license": "AGPL-3",
    "depends": ['core'],
    "description":
    '''
        该模块继承自 core 模块，进一步扩展定义了商品及其相关的类。
    ''',
    "data": [
        'security/groups.xml',
        'view/goods_view.xml',
        'view/goods_class_view.xml',
        'action/goods_action.xml',
        'menu/goods_menu.xml',
        'security/ir.model.access.csv',
    ],
    'demo': ['demo/goods_demo.xml'],
}
