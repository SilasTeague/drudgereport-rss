from feedgen.feed import FeedGenerator

fg = FeedGenerator()
fg.description('An RSS feed mapping the contents of drudgereport.com')
fg.title('Drudge Report RSS')
fg.link( href='http://localhost:8000/', rel='self')

fg.rss_file('rss.xml')