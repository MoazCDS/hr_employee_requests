# -*- coding: utf-8 -*-

##############################################################################
#    Copyright (c) 2021 CDS Solutions SRL. (http://cdsegypt.com)
#    Maintainer: Eng.Ramadan Khalil (<ramadan.khalil@cdsegypt.com>)
#    It is forbidden to publish, distribute, sublicense, or sell copies
#    of the Software or modified copies of the Software.
##############################################################################
{
    'name': "HR Employee Request",
    'summary': """
        Employee HR Request Management with Approval Workflow.
        Allows employees to submit requests and HR managers to review, approve, or reject them.
    """,
    'description': """
        This module introduces a complete Employee Request management system integrated with the HR app.
    
        Employees can create requests related to various HR topics (such as permissions, leaves, documents, or internal requests) and submit them for review. Each request is linked to an employee and categorized by a configurable Request Type.
        
        Key Features:
        - Create and manage employee requests with priority and request dates
        - Configurable Request Types managed by HR administrators
        - Request workflow with multiple states: Draft, Reviewing, Approved, Done, and Rejected
        - Role-based access control:
            - Employees can only view and manage their own requests
            - HR Managers can view, review, approve, reject, and complete all requests
        - Secure record rules to ensure proper data visibility
        - Integrated menu under the Employees application for easy access
        
        This module is designed to streamline internal HR request workflows, improve transparency, and centralize employee–HR communication within Odoo.
    """,
    'author': "CDS Solutions SRL",
    'website': "www.cdsegypt.com",
    'contributors': [
        'Ramadan Khalil <rkhalil1990@gmail.com>',
        'Moaz Elbahr <moaz.elbahr@cdsegypt.com>',
    ],
    'version': '19.1',
    'depends': ['hr'],
    'data': [
        "security/ir.model.access.csv",
        "security/ir_rule.xml",
        "views/base_menu.xml",
        "views/employee_request_view.xml",
        "views/employee_request_type_view.xml",
    ],
    'license': 'OPL-1',
    "pre_init_hook": None,
    "post_init_hook": None,
}
