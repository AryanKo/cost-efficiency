"""Initial migration

Revision ID: d8c998c302be
Revises: 
Create Date: 2026-05-16 22:01:43.185998

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd8c998c302be'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # suppliers table
    op.create_table(
        'suppliers',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('location', sa.String(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_suppliers_id'), 'suppliers', ['id'], unique=False)
    op.create_index(op.f('ix_suppliers_name'), 'suppliers', ['name'], unique=False)

    # materials table
    op.create_table(
        'materials',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('category', sa.String(), nullable=False),
        sa.Column('unit', sa.String(), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_materials_id'), 'materials', ['id'], unique=False)
    op.create_index(op.f('ix_materials_name'), 'materials', ['name'], unique=False)
    op.create_index(op.f('ix_materials_category'), 'materials', ['category'], unique=False)

    # cost_factors table
    op.create_table(
        'cost_factors',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_cost_factors_id'), 'cost_factors', ['id'], unique=False)
    op.create_index(op.f('ix_cost_factors_name'), 'cost_factors', ['name'], unique=True)

    # current_pricing table
    op.create_table(
        'current_pricing',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('supplier_id', sa.Integer(), nullable=False),
        sa.Column('material_id', sa.Integer(), nullable=False),
        sa.Column('factor_id', sa.Integer(), nullable=False),
        sa.Column('value', sa.Float(), nullable=False),
        sa.Column('unit_price', sa.Float(), nullable=True),
        sa.Column('currency', sa.String(), nullable=False),
        sa.Column('minimum_order_quantity', sa.Float(), nullable=False),
        sa.Column('unit_type', sa.String(), nullable=True),
        sa.Column('effective_date', sa.DateTime(timezone=True), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.ForeignKeyConstraint(['factor_id'], ['cost_factors.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['material_id'], ['materials.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['supplier_id'], ['suppliers.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('supplier_id', 'material_id', 'factor_id', name='uix_supplier_material_factor')
    )
    op.create_index(op.f('ix_current_pricing_factor_id'), 'current_pricing', ['factor_id'], unique=False)
    op.create_index(op.f('ix_current_pricing_id'), 'current_pricing', ['id'], unique=False)
    op.create_index(op.f('ix_current_pricing_material_id'), 'current_pricing', ['material_id'], unique=False)
    op.create_index(op.f('ix_current_pricing_supplier_id'), 'current_pricing', ['supplier_id'], unique=False)

    # pricing_history table
    op.create_table(
        'pricing_history',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('supplier_id', sa.Integer(), nullable=False),
        sa.Column('material_id', sa.Integer(), nullable=False),
        sa.Column('factor_id', sa.Integer(), nullable=False),
        sa.Column('old_value', sa.Float(), nullable=True),
        sa.Column('new_value', sa.Float(), nullable=False),
        sa.Column('old_unit_price', sa.Float(), nullable=True),
        sa.Column('new_unit_price', sa.Float(), nullable=True),
        sa.Column('currency', sa.String(), nullable=False),
        sa.Column('minimum_order_quantity', sa.Float(), nullable=False),
        sa.Column('unit_type', sa.String(), nullable=True),
        sa.Column('effective_date', sa.DateTime(timezone=True), nullable=False),
        sa.Column('changed_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.ForeignKeyConstraint(['factor_id'], ['cost_factors.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['material_id'], ['materials.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['supplier_id'], ['suppliers.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_pricing_history_factor_id'), 'pricing_history', ['factor_id'], unique=False)
    op.create_index(op.f('ix_pricing_history_id'), 'pricing_history', ['id'], unique=False)
    op.create_index(op.f('ix_pricing_history_material_id'), 'pricing_history', ['material_id'], unique=False)
    op.create_index(op.f('ix_pricing_history_supplier_id'), 'pricing_history', ['supplier_id'], unique=False)


def downgrade() -> None:
    op.drop_table('pricing_history')
    op.drop_table('current_pricing')
    op.drop_table('cost_factors')
    op.drop_table('materials')
    op.drop_table('suppliers')
