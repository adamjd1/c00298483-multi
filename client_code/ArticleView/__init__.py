from ._anvil_designer import ArticleViewTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
from ..ArticleEdit import ArticleEdit
from datetime import datetime
import anvil.server


class ArticleView(ArticleViewTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)

  @property
  def item(self):
    return self._item

  @item.setter
  def item(self, value):
    self._item = value
    self.title_label.text = value["title"]
    self.content_label.text = value["content"]

    if value["category"]:
      self.category_label.text = value["category"]["name"]
    else:
      self.category_label.text = "No category"

    if value["image"]:
      self.image_1.source = value["image"]
      self.image_1.visible = True
    else:
      self.image_1.visible = False

  def edit_article_button_click(self, **event_args):
    # Create a copy of the existing article from the Data Table
    article_copy = dict(self.item)
    # alert displaying theArticleEdit Form
    # set `self.item` part ArticleEdit to copy to be updated
    save_clicked = alert(
      content=ArticleEdit(item=article_copy),
      title="Update Article",
      large=True,
      buttons=[("Save", True), ("Cancel", False)],
    )
    # Save = update
    if save_clicked:
      anvil.server.call("update_article", self.item, article_copy)

      # MANUALLY refresh the article display
      self.item = self.item  # item setter to update the display

  def delete_article_button_click(self, **event_args):
    # Get the user to confirm if they wish to delete the article
    # If yes, raise the 'x-delete-article' event on the parent
    # (which is the articles_panel on Homepage)
    if confirm("Are you sure you want to delete {}?".format(self.item["title"])):
      self.parent.raise_event("x-delete-article", article=self.item)
