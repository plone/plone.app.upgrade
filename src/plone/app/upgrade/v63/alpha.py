from zope.component.hooks import getSite

import logging

logger = logging.getLogger(__name__)


def add_security_txt(context):
    """Install the default disclosure policy on existing sites."""
    from Products.CMFPlone.setuphandlers import ensure_security_txt

    ensure_security_txt(getSite())
