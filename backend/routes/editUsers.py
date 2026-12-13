from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from sqlalchemy import select

from ..authentication import get_hasher, roles_required
from ..extensions import db
from ..models.user_models import User, UserRole
