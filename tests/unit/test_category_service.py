import models
from custom_exceptions.business_rule_exception import BusinessRuleException
from dtos.categories import CreateCategoryReq


def test_delete_category_with_items_raises(self):
    created = self.service.create(CreateCategoryReq(name='Kamerat'))
    self.session.add(models.Item(name='Canon EOS R50', category_id=created.id))
    self.session.commit()

    with self.assertRaises(BusinessRuleException) as ctx:
        self.service.delete(created.id)

    self.assertIn('still has items', str(ctx.exception))
    # kategoria on yhä tallella
    self.assertIsNotNone(self.service.get_by_id(created.id))