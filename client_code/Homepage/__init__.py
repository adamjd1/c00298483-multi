from ._anvil_designer import HomepageTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..ArticleEdit import ArticleEdit


class Homepage(HomepageTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    anvil.users.login_with_form()  # ADD THIS LINE
    self.refresh_articles()
    # Set an event handler on the RepeatingPanel
    self.articles_panel.set_event_handler("x-delete-article", self.delete_article)

  def refresh_articles(self):
    self.articles_panel.items = anvil.server.call("get_articles")

  def add_article_button_click(self, **event_args):
    new_article = {}
    save_clicked = alert(
      content=ArticleEdit(item=new_article),
      title="Add Article",
      large=True,
      buttons=[("Save", True), ("Cancel", False)]
    )
    if save_clicked:
      anvil.server.call('add_article', new_article)  # Now matches the server function
      self.refresh_articles()

  def delete_article(self, article, **event_args):
    # Delete the article
    anvil.server.call("delete_article", article)
    self.refresh_articles()  # Refresh to remove the deleted article
