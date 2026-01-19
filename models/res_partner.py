# -*- coding: utf-8 -*-
from random import randint
import random

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class PartnerProgramOwner(models.Model):
    _name = 'res.partner.programowner'
    _order = 'name'
    _description = 'Program Owner'

    def _get_default_color(self):
        return random.randint(1, 11)

    name = fields.Char(string='Name', required=True, translate=True)


class PartnerTransactionsDEIAv(models.Model):
    _name = 'res.partner.transactionsdeia'
    _order = 'name'
    _description = 'Program Owner'

    def _get_default_color(self):
        return random.randint(1, 11)

    name = fields.Char(string='Description', required=True, translate=True)
    transactionDate = fields.Date(string='Transaction Date', required=True)
    amount = fields.Integer(required=True)
    methodOfTransaction = fields.Char(
        string=' Method of Transaction',
        required=True,
        translate=True,
    )
    color_idx = fields.Integer(string='Color', default=10)


class PartnerServiceparticipation(models.Model):
    _name = 'res.partner.serviceparticipation'
    _order = 'name'
    _description = 'Service Participation'

    def _get_default_color(self):
        return random.randint(1, 11)

    name = fields.Char(string='Name', required=True, translate=True)
    color_idx = fields.Integer(string='Color', default=10)


class PartnerNOCList(models.Model):
    _name = 'res.partner.noclist'
    _order = 'name'
    _description = 'NOC list'

    def _get_default_color(self):
        return random.randint(1, 11)

    code = fields.Integer(string='Code', required=True)
    name = fields.Char(string='Description', required=True, translate=True)
    color_idx = fields.Integer(
        string='Color',
        default=_get_default_color,
        invisible=True,
        readonly=True,
    )


class PartnerServiceinterest(models.Model):
    _name = 'res.partner.serviceinterest'
    _order = 'name'
    _description = 'Service Interest'

    def _get_default_color(self):
        return random.randint(1, 11)

    name = fields.Char(string='Name', required=True, translate=True)
    color_idx = fields.Integer(string='Color', default=_get_default_color)


class Partner(models.Model):
    _inherit = 'res.partner'

    # -------------------------------------------------------------------------
    # Constraints (additional)
    # -------------------------------------------------------------------------

    @api.constrains('function')
    def _check_sale_lines1(self):
        for record in self:
            if record.function:
                if len(record.function) > 5:
                    raise ValidationError(
                        'Job Position: Not more than 5 characters, currently: '
                        + str(len(record.function))
                    )

    @api.constrains('category_id')
    def _check_sale_lines2(self):
        for record in self:
            if len(record.category_id) > 2:
                raise ValidationError('Tags: Not more than 2 items')

    # -------------------------------------------------------------------------
    # Helper / color
    # -------------------------------------------------------------------------

    def _get_default_color(self):
        return randint(1, 11)

    # -------------------------------------------------------------------------
    # Additional fields
    # -------------------------------------------------------------------------

    # Misc
    is_achev = fields.Boolean(string='Achev staff member')

    # Company options
    legal_name = fields.Char(string='Legal/Registered Name')
    corp_fields = fields.Html(string='Corporation Name')

    operation_name = fields.Char(string='Operation Name')
    industry_nameDD = fields.Selection(
        [('test', 'Test')],
        string="PLACEHOLDER",
    )
    employer_sizeDD = fields.Selection(
        [
            ('0-50', '0-50'),
            ('50-100', '50-100'),
            ('100-500', '100-500'),
            ('above 500', 'above 500'),
        ],
        string="Size of the Employer",
    )
    established_year = fields.Integer(string='Year of Establishment')

    # Individual options
    programowner = fields.Many2many(
        'res.partner.programowner',
        string="Program Owner",
    )
    achev_contact_owner = fields.Many2one(
        'res.users',
        string='Achev Contact Owner',
        help='The internal user in charge of this program.',
    )
    date_of_birth = fields.Datetime(string="Date of Birth")
    gender = fields.Selection(
        [('male', 'Male'), ('female', 'Female'), ('other', 'Other')],
        string="Gender",
    )
    relationship_to_clientsDD = fields.Selection(
        [
            ('spouse', 'Spouse'),
            ('parentChild', 'Parent/Child'),
            ('company', 'Company'),
            ('other', 'Other - please specify'),
        ],
        string="Relationship to other clients",
    )
    do_not_contact = fields.Selection(
        [('no', 'No'), ('yes', 'Yes')],
        string="Consent for marketing emails",
    )

    # EO
    registered_for_EO_employer_EO = fields.Selection(
        [('no', 'No'), ('yes', 'Yes')],
        string="Registered for EO employer",
        default='no',
    )
    cams_id_EO = fields.Integer(string='CAMS ID')
    cams_registration_date_EO = fields.Datetime(string="Select date")
    status = fields.Selection(
        [('active', 'Active'), ('inactive', 'Inactive')],
        string="Status",
    )
    general_notes_EO = fields.Html(string='Notes')
    serviceparticipation = fields.Many2many(
        'res.partner.serviceparticipation',
        string="Service Participation",
    )
    placement_incentive_serviceparticipation = fields.Integer(
        string='Placement incentive $ amount'
    )
    cojg_training_serviceparticipation = fields.Integer(
        string='COJG- Training $ amount'
    )
    placement_incentive_serviceinterest = fields.Integer(
        string='Placement incentive $ amount'
    )
    cojg_training_serviceinterest = fields.Integer(
        string='COJG- Training $ amount'
    )
    serviceinterest = fields.Many2many(
        'res.partner.serviceinterest',
        string="Service Interest",
    )
    guest_speaker = fields.Selection(
        [('no', 'No'), ('yes', 'Yes')],
        string="Willing to be a guest speaker",
    )
    noclist = fields.Many2many(
        'res.partner.noclist',
        string="NOC List",
    )

    # Fundraising
    prospects_vs_funders_Fundraising = fields.Selection(
        [('prospects', 'Prospects'), ('funders', 'Funders')],
        string="Prospects vs Funders",
    )
    date_of_birth_Fundraising = fields.Datetime(string="Date of Birth")
    gender_Fundraising = fields.Selection(
        [('male', 'Male'), ('female', 'Female'), ('other', 'Other')],
        string="Gender",
    )
    relationship_to_clientsDD_Fundraising = fields.Selection(
        [
            ('spouse', 'Spouse'),
            ('parentChild', 'Parent/Child'),
            ('company', 'Company'),
            ('other', 'Other - please specify'),
        ],
        string="Relationship to other clients",
    )
    general_notes_Fundraising = fields.Html(string='Notes')
    history_of_client_startDate_Fundraising = fields.Datetime(
        string="enter start date"
    )
    history_of_client_endDate_Fundraising = fields.Datetime(
        string="enter end date"
    )
    constituent_code_Fundraising = fields.Char(string='Please enter code')
    constituent_code_startDate_Fundraising = fields.Datetime(
        string="enter start date"
    )
    constituent_code_endDate_Fundraising = fields.Datetime(
        string="enter end date"
    )
    client_owner = fields.Many2one(
        'res.users',
        string='Client Owner',
        help='Client Owner.',
    )
    charitable_tax_receipt = fields.Integer(string='gift ID #')

    # GR TAB Fields
    party_affiliation_GR = fields.Selection(
        [
            ('bq', 'Bloc Québécois'),
            ('conservative', 'Conservative Party of Canada'),
            ('green', 'Green Party of Canada'),
            ('independent', 'Independent'),
            ('liberal', 'Liberal Party of Canada'),
            ('ndp', 'New Democratic Party'),
            ('progressive_conservative', 'Progressive Conservative'),
            ('none', 'None'),
            ('other', 'Other'),
        ],
        string="Party Affiliation",
    )
    follow_up_date_GR = fields.Datetime(string='Follow up date')
    general_notes_GR = fields.Html(string='Notes')
    government_level_GR = fields.Selection(
        [
            ('federal', 'Federal'),
            ('provincial', 'Provincial'),
            ('regional', 'Regional'),
            ('municipal', 'Municipal'),
        ],
        string="Government Level",
    )
    jurisdiction_notes_GR = fields.Html(string='Jurisdiction Notes')

    # DEIA fields
    primary_contact_DEIA = fields.Many2one(
        'res.users',
        string='Primary Contact',
        help='Primary Contact.',
    )
    number_of_employees_DEIA = fields.Integer(
        string='# of employees',
        size=5,
    )
    main_contact_DEIA = fields.Char(string='Main Contact Person')
    ceo_DEIA = fields.Char(string='CEO')
    method_of_contact_DEIA = fields.Selection(
        [
            ('referral', 'Referral'),
            ('reached_out_to_us', 'Reached out to us'),
            ('reached_out_to_them', 'Reached out to them'),
            ('internal_referral', 'Internal referral'),
        ],
        string="Method of contact",
    )
    prospect_for_DEIA = fields.Char(string='Prospect for')
    relationship_phase_DEIA = fields.Selection(
        [
            ('send_invite_to_next_round_table_event', 'Send invite to next Round Table event'),
            ('schedule_next_training_sessions', 'Schedule next training sessions'),
            ('schedule assessment', 'Schedule assessment'),
        ],
        string="Relationship Phase",
    )
    bio_DEIA = fields.Html(string='Bio')
    transactions_DEIA = fields.Many2many(
        'res.partner.transactionsdeia',
        string="Transactions DEIA",
    )
    documents_url_field_DEIA = fields.Char(
        string='URL',
        default='https://iachev.sharepoint.com/sites/CRMDocumentStorage/Shared%20Documents/Forms/AllItems.aspx?id=%2fsites%2fCRMDocumentStorage%2fShared%20Documents%2fDEI&viewid=8a63f1f4%2Dc8ca%2D4a6d%2Dbbd8%2D36928e4fc0d6',
    )

    # NAIC
    naic_code = fields.Integer(string='NAIC Code', size=5)
    naic_title = fields.Char(string='NAIC Title')
    naic_description = fields.Char(string='NAIC Description')

    # Address type (extra)
    address_type = fields.Selection(
        [
            ('primary', 'Primary Address'),
            ('registered', 'Registered Address'),
            ('operation', 'Operation Address'),
            ('branch ', 'Branch  Address'),
        ],
        string='Contact',
    )

    # Corporation / type helpers
    is_corporation = fields.Boolean(
        string='Is a Company',
        default=False,
        help="Check if the contact is a company, otherwise it is a person",
    )
    testr = fields.Selection(
        [
            ('person', 'Individual'),
            ('company', 'Company'),
            ('corporation', 'Corporation'),
        ],
        string='testr',
    )
    has_corporation = fields.Selection(
        [('no', 'No'), ('yes', 'Yes')],
        string="Has affiliated corporation",
    )

    # Extra color field
    color_idx = fields.Integer(string='Color', default=_get_default_color)

    # Custom payment term field
    property_payment_term_id1 = fields.Many2one(
        'account.payment.term',
        company_dependent=True,
        string='Customer Payment Terms',
        domain="[('company_id', 'in', [current_company_id, False])]",
        help=(
            "This payment term will be used instead of the default one for "
            "sales orders and customer invoices"
        ),
    )

    # -------------------------------------------------------------------------
    # Additional methods
    # -------------------------------------------------------------------------

    # (Unused compute in your file, kept as-is)
    def _compute_phone(self):
        for partner in self:
            partner.phone = 1 + partner.phone

    def _compute_phone_preface(self):
        for partner in self:
            partner.phone_preface = "1"

    @api.onchange('phone')
    def onchange_phone(self):
        if type(self.phone) != type(True):
            if self.phone[:2] != "+1":
                self.phone = "+1" + str(self.phone)
