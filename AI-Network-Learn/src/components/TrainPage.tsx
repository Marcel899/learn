import { useState } from 'react';
import { Box, Button, Chip, FormControl, InputLabel, LinearProgress, List, ListItemButton, ListItemIcon, ListItemText, MenuItem, Paper, Select, Stack, Typography } from '@mui/material';
import { useNavigate, useParams } from 'react-router-dom';
import { useLang } from '../context/LanguageContext';
import { useProgress } from '../context/ProgressContext';
import ExerciseView from './ExerciseView';

export default function TrainPage() {
  const { exerciseId } = useParams();
  const navigate = useNavigate();
  const { completed, scores, reset } = useProgress();
  const { exercises, topics, t } = useLang();
  const [topic, setTopic] = useState('all');
  const [difficulty, setDifficulty] = useState('all');

  const list = exercises.filter((e) => (topic === 'all' || e.topicId === topic) && (difficulty === 'all' || e.difficulty === difficulty));
  const done = exercises.filter((e) => completed.includes(e.id)).length;
  const selected = exercises.find((e) => e.id === exerciseId);

  const status = (id: string) => (completed.includes(id) ? '✅' : scores[id] && !scores[id].lastCorrect ? '❌' : '○');
  const statusLabel = (id: string) => (completed.includes(id) ? t.stDone : scores[id] ? t.stWrong : t.stNew);

  return (
    <Box sx={{ display: 'flex', flexDirection: { xs: 'column', md: 'row' }, gap: 3 }}>
      <Paper component="aside" aria-label={t.exercises} sx={{ width: { md: 320 }, flexShrink: 0, p: 2, alignSelf: 'flex-start' }}>
        <Typography id="progress-label" fontWeight="bold">{t.completed(done, exercises.length)}</Typography>
        <LinearProgress variant="determinate" value={(done / exercises.length) * 100} aria-labelledby="progress-label" sx={{ my: 1, height: 8, borderRadius: 4 }} />
        <Stack direction="row" gap={1} sx={{ my: 2 }}>
          <FormControl size="small" fullWidth>
            <InputLabel id="f-topic">{t.topic}</InputLabel>
            <Select labelId="f-topic" label={t.topic} value={topic} onChange={(e) => setTopic(e.target.value)}>
              <MenuItem value="all">{t.all}</MenuItem>
              {topics.map((t) => <MenuItem key={t.id} value={t.id}>{t.title}</MenuItem>)}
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
          {list.map((e) => (
            <ListItemButton key={e.id} selected={e.id === exerciseId} onClick={() => navigate(`/train/${e.id}`)}>
              <ListItemIcon sx={{ minWidth: 32 }} aria-label={statusLabel(e.id)}>{status(e.id)}</ListItemIcon>
              <ListItemText primary={e.title} secondary={`${e.type} · ${t[e.difficulty]}${scores[e.id] ? ` · ${t.score} ${scores[e.id].score}` : ''}`} />
            </ListItemButton>
          ))}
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
              <Chip size="small" variant="outlined" label={selected.type} />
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
