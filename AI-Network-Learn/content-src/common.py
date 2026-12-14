ARTICLES=[]
def Q(q,opts,ans,expl): return dict(q=q,options=opts,answer=ans,explain=expl)
def art(id,cat,diagram,code,related,en,de):
    ARTICLES.append(dict(id=id,category=cat,diagram=diagram,code=code,related=related,en=en,de=de))
