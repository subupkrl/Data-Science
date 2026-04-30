from fastai.text.all import *
import pandas as pd


path = untar_data(URLs.AG_NEWS)

df = pd.read_csv(path/'train.csv', header=None)
df.columns = ['label', 'title', 'description']
df['text'] = df['title'] + ' ' + df['description']
df.to_csv(path/'train_modified.csv', index=False)


dls = TextDataLoaders.from_csv(path, 'train_modified.csv', text_col='text', label_col='label', valid_pct=0.2, is_lm=False)


learn = text_classifier_learner(dls, AWD_LSTM, drop_mult=0.5, metrics=accuracy)
learn.fit_one_cycle(1, 1e-2)


accuracy = learn.validate()[1]
print(f"Accuracy: {accuracy}")