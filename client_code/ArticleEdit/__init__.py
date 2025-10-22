from ._anvil_designer import ArticleEditTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class ArticleEdit(ArticleEditTemplate):
  def __init__(self, item=None, **properties):
    self.init_components(**properties)
    self.item = item if item is not None else {}

    # Set up categories dropdown
    self.categories = [(cat["name"], cat) for cat in app_tables.categories.search()]
    self.category_box.items = self.categories

  def save_button_click(self, **event_args):
    # CAPTURE ALL DATA WHEN SAVE IS CLICKED
    self.item["title"] = self.title_box.text
    self.item["content"] = self.content_box.text
    self.item["category"] = self.category_box.selected_value
    self.raise_event("x-close-alert", value=True)

  def cancel_button_click(self, **event_args):
    self.raise_event("x-close-alert", value=False)

  def image_uploader_change(self, file, **event_args):
    self.item["image"] = file

def __init__(self, item=None, **properties):
  self.init_components(**properties)
  self.item = item if item is not None else {}
