"""Shared authoring correction for the French/German reading and writing builders."""
MAIN=('Read the whole text once. Ask who or what it is mainly about, and what the writer says about that subject. State the main idea in one sentence. Then read again to find the details that support it.','Find the main idea',['read the whole text','identify the subject','summarise the main idea','check the supporting details'])
PURPOSE=('Writing lets us share information, ideas and feelings with a reader who is not beside us. A written message can be kept and read again. Decide who will read it and what you want the reader to know or do.','Purpose and audience',['share information, ideas and feelings','identify the intended reader','choose the purpose of the message','keep a record to read again'])
READER=('An invitation tells a friend what is happening, where and when. A shopping list helps someone remember what to buy. Use clear sentences, then check that the reader has enough information to understand and respond.','Help the reader',['include the necessary details','use clear sentences','check meaning before spelling','read the message as its reader'])
PURPOSE_QUIZ=[('m','Why is it useful to write a message?','The reader can keep it and read it again',['Writing makes the reader unnecessary','Written messages never need checking','Every message must be a long essay']),('m','Before writing, what should you decide?','Who will read it and what the message should achieve',['Which words are the longest','How to avoid giving necessary details','How to copy a message without understanding it'])]
MAIN_QUIZ=[('m','What should you do first to find the main idea?','Read the whole text to identify its subject and central message',['Choose a difficult word at random','Read only the last word','Count the punctuation marks']),('m','What is a supporting detail?','Information that helps explain or support the main idea',['An unrelated fact','Always the title alone','A guessed answer with no evidence'])]

def align_specs(skill,t1,t2,t3):
 if skill=='rd':
  t1,t3=t3,t1;t1['name']='Reading for the Main Idea';t1['beats']=[MAIN,t2['beats'][0]]+t1['beats'];t1['quiz']=MAIN_QUIZ+t1['quiz'][2:]
 elif skill=='wr':
  t3['name']='Writing to Communicate';t3['beats']=[PURPOSE,READER]+t3['beats'];t3['quiz']=PURPOSE_QUIZ+t3['quiz'][2:]
  r=t3['rev'];t3['rev']=(r[0],r[1],['Writing shares information, ideas and feelings.','Identify the audience and purpose before writing.','Give enough details for the reader to understand and respond.']+r[2],*r[3:])
 return [t1,t2,t3]

def align_generated_headings(module):
 """Relabel derived surfaces after moving teaching items between topics.

 Only another topic's exact title is stale: descriptive authored page headings
 remain intact. Bodies, questions, artwork and outcome ids are not changed.
 """
 titles = {topic['title'] for topic in module['topics']}
 changes = []
 for topic in module['topics']:
  for item in topic['items']:
   for page in item.get('pages', []):
    old = page.get('title', '')
    suffix = ': worked examples' if page.get('type') == 'board' and old.endswith(': worked examples') else ''
    if not suffix and page.get('type') != 'revnotes':
     continue
    base = old[:-len(suffix)] if suffix else old
    if base in titles and base != topic['title']:
     page['title'] = topic['title'] + suffix
     changes.append(dict(topic=topic['id'], before=old, after=page['title']))
 return changes
