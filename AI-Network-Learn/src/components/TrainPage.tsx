import { useState } from 'react';
import { Box, Button, Chip, FormControl, InputLabel, LinearProgress, List, ListItemButton, ListItemIcon, ListItemText, ListSubheader, MenuItem, Paper, Select, Stack, Typography } from '@mui/material';
import { useNavigate, useParams } from 'react-router-dom';
import { useLang } from '../context/LanguageContext';
import { useProgress } from '../context/ProgressContext';
import ExerciseView from './ExerciseView';

const TYPE_ORDER = ['python', 'terminal', 'http-builder', 'dns-quiz', 'multiple-choice'];

export default function TrainPage() {
  const { exerciseId } = useParams();
  const navigate = useNavigate();
  const { completed, scores, reset } = useProgress();
  const { exercises, topics, t } = useLang();
  const [type, setType] = useState('all');
  const [topic, setTopic] = useState('all');
  const [difficulty, setDifficulty] = useState('all');

  const list = exercises.filter((e) => (type === 'all' || e.type === type) && (topic === 'all' || e.topicId === topic) && (difficulty === 'all' || e.difficulty === difficulty));
  const done = exercises.filter((e) => completed.includes(e.id)).length;
  const selected = exercises.find((e) => e.id === exerciseId);
  const usedTopics = topics.filter((tp) => exercises.some((e) => e.topicId === tp.id && (type === 'all' || e.type === type)));

  const status = (id: string) => (completed.includes(id) ? 'done' : scores[id] && !scores[id].lastCorrect ? 'wrong' : '');
  const statusLabel = (id: string) => (completed.includes(id) ? t.stDone : scores[id] ? t.stWrong : t.stNew);
  const wide = selected && (selected.type === 'python' || selected.type === 'terminal');

  return (
    <Box sx={{ display: 'flex', flexDirection: { xs: 'column', md: 'row' }, gap: 3 }}>
      <Paper component="aside" aria-label={t.exercises} sx={{ width: { md: wide ? 280 : 320 }, flexShrink: 0, p: 2, alignSelf: 'flex-start', position: { md: 'sticky' }, top: { md: 88 }, maxHeight: { md: 'calc(100vh - 110px)' }, overflowY: 'auto' }}>
        <Typography id="progress-label" fontWeight="bold">{t.completed(done, exercises.length)}</Typography>
        <LinearProgress variant="determinate" value={(done / exercises.length) * 100} aria-labelledby="progress-label" sx={{ my: 1, height: 8, borderRadius: 4 }} />
        <Stack direction="row" gap={0.75} flexWrap="wrap" sx={{ mt: 2 }} role="group" aria-label={t.type}>
          {['all', ...TYPE_ORDER].map((ty) => (
            <Chip key={ty} size="small" label={ty === 'all' ? t.all : t.typeNames[ty]} color={type === ty ? 'primary' : 'default'}
              variant={type === ty ? 'filled' : 'outlined'} onClick={() => { setType(ty); setTopic('all'); }} />
          ))}
        </Stack>
        <Stack direction="row" gap={1} sx={{ my: 2 }}>
          <FormControl size="small" fullWidth>
            <InputLabel id="f-topic">{t.topic}</InputLabel>
            <Select labelId="f-topic" label={t.topic} value={topic} onChange={(e) => setTopic(e.target.value)}>
              <MenuItem value="all">{t.all}</MenuItem>
              {usedTopics.map((tp) => <MenuItem key={tp.id} value={tp.id}>{tp.title}</MenuItem>)}
            </Select>
          </FormControl>
          <FormControl size="small" fullWidth>
            <InputLabel id="f-diff">{t.difficulty}</InputLabel>
            <Select labelId="f-diff" label={t.difficulty} value={difficulty} onChange={(e) => setDifficulty(e.target.value)}>
              <MenuItem value="all">{t.all}</MenuItem>
              <MenuItem value="easy">{t.easy}</MenuItem>
              <MenuItem value="medium">{t.medium}</MenuItem>
              <MenuItem value="hard">{t.hard}</MenuItem>
            </Select>
          </FormControl>
        </Stack>
        <List component="nav" aria-label={t.exerciseList} dense>
          {TYPE_ORDER.map((ty) => {
            const group = list.filter((e) => e.type === ty);
            if (!group.length) return null;
            return (
              <li key={ty}>
                <ul style={{ padding: 0 }}>
                  <ListSubheader sx={{ lineHeight: '32px', fontWeight: 700, bgcolor: 'background.paper' }}>
                    {t.typeNames[ty]} · {group.filter((e) => completed.includes(e.id)).length}/{group.length}
                  </ListSubheader>
                  {group.map((e) => (
                    <ListItemButton key={e.id} selected={e.id === exerciseId} onClick={() => navigate(`/train/${e.id}`)}>
                      <ListItemIcon sx={{ minWidth: 26 }} aria-label={statusLabel(e.id)}><span className={`status-dot ${status(e.id)}`} /></ListItemIcon>
                      <ListItemText primary={e.title} secondary={`${t[e.difficulty]}${scores[e.id] ? ` · ${t.score} ${scores[e.id].score}` : ''}`} />
                    </ListItemButton>
                  ))}
                </ul>
              </li>
            );
          })}
          {list.length === 0 && <Typography color="text.secondary" sx={{ p: 1 }}>{t.noExercises}</Typography>}
        </List>
        <Button size="small" color="error" onClick={() => { if (confirm(t.resetConfirm)) reset(); }}>{t.reset}</Button>
      </Paper>

      <Paper sx={{ flex: 1, p: { xs: 2, md: 4 }, minWidth: 0 }}>
        {selected ? (
          <>
            <Stack direction="row" gap={1} alignItems="center" flexWrap="wrap">
              <Typography variant="h5" component="h2">{selected.title}</Typography>
              <Chip size="small" label={t[selected.difficulty]} />
              <Chip size="small" variant="outlined" label={t.typeNames[selected.type]} />
            </Stack>
            <Typography color="text.secondary" sx={{ mb: 2 }}>{selected.description}</Typography>
            <ExerciseView key={selected.id + t.submit} exercise={selected} />
          </>
        ) : (
          <Typography>{t.selectExercise}</Typography>
        )}
      </Paper>
    </Box>
  );
}
