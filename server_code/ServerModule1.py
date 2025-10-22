import anvil.google.auth, anvil.google.drive, anvil.google.mail
from anvil.google.drive import app_files
import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime


@anvil.server.callable
def get_articles():
  return app_tables.articles.search(tables.order_by("created", ascending=False))


@anvil.server.callable
def add_article(article_data):
  app_tables.articles.add_row(
    title=article_data["title"],
    content=article_data["content"],
    category=article_data["category"],
    image=article_data.get("image"),
    created=datetime.now(),
    updated=datetime.now(),
  )


@anvil.server.callable
def update_article(article, article_dict):
  if app_tables.articles.has_row(article):
    article_dict["updated"] = datetime.now()
    article.update(**article_dict)
  else:
    raise Exception("Article does not exist")


@anvil.server.callable
def delete_article(article):
  # check that the article being deleted exists in the Data Table
  if app_tables.articles.has_row(article):
    article.delete()
  else:
    raise Exception("Article does not exist")


# This is a server module. It runs on the Anvil server,
# rather than in the user's browser.
#
# To allow anvil.server.call() to call functions here, we mark
# them with @anvil.server.callable.
# Here is an example - you can replace it with your own:
#
# @anvil.server.callable
# def say_hello(name):
#   print("Hello, " + name + "!")
#   return 42
#
