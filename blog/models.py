# Imported to access Django's configured User model
from django.conf import settings
from django.db import models
from django.utils import timezone
from django.urls import reverse

#This creates a custom manager which when delcared will give the status as published 
class PublishedManager(models.Manager):
    def get_queryset(self): 
        return(
            super().get_queryset().filter(status =Post.Status.PUBLISHED)
        )


class Post(models.Model): 
    # enumeration applied here DF, PB means value stored in database
    # Draft, Published means human readable value
    # name of the variable DRAFT, PUBLISHED
    objects = models.Manager() #default manager
    published = PublishedManager() #published Manager
    class Status(models.TextChoices): 
        DRAFT = "DF","Draft"
        PUBLISHED = "PB" , "Published"

    title = models.CharField(max_length = 250)
    slug = models.SlugField(max_length = 250,unique_for_date = "publish")
    body = models.TextField()
    publish = models.DateTimeField(default = timezone.now)
    #stores anytime the value was changed
    created = models.DateTimeField(auto_now_add = True)
    #stores time that the value was created
    updated = models.DateTimeField(auto_now = True)


    # one to many relation
    author = models.ForeignKey(
        #connects post with user model
        settings.AUTH_USER_MODEL,
        on_delete =models.CASCADE,
        related_name="blog_posts",
        null = True
    )
    # enumeration choice
    status = models.CharField(
        max_length = 2,
        choices = Status,
        default = Status.DRAFT
    )
    # metadata = type of data which describe a data
    # check constrait title__iexact = meaning caseinsenstive check for PHP name for the constraint as name
    class Meta: 
        ordering = ["-publish"]
        # for faster indexing for future done for publish
        indexes = [
            models.Index(fields=["-publish"])
        ]
        constraints = [
            models.CheckConstraint(
                condition = ~models.Q(title__iexact="PHP"),
                name="title_contains_php"
            )
        ]


    def __str__(self): 
        return self.title
    #what it does is it dynamically generates url from namespace and post_detail using reverse function (link in dc computer(sangit xetra))
    def get_absolute_url(self): 
        return reverse(
            "blog:post_detail",
            args=[self.publish.year,self.publish.month,self.publish.day,self.slug]
        )

class FavoritePost(models.Model):
    #just google it
    pk = models.CompositePrimaryKey(
        'user','post'
    )
    #one user can have many favorite post
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE
    )
    #one post can have many favorite post
    post = models.ForeignKey(
        'blog.Post',
        on_delete = models.CASCADE
    )
    created = models.DateTimeField(auto_now = True)