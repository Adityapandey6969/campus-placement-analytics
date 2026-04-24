import React, { useState, useEffect } from 'react';
import {
  Typography, Box, Paper, Grid, TextField, Button,
  Avatar, Divider, Alert, CircularProgress, Chip
} from '@mui/material';
import { CloudUpload as CloudUploadIcon, Save as SaveIcon, Edit as EditIcon } from '@mui/icons-material';
import api from '../../services/api';

interface ProfileData {
  student_id?: number;
  name: string; roll_number: string; department: string; batch_year: string;
  cgpa: string; tenth_percentage: string; twelfth_percentage: string; backlogs: number;
}

const Profile: React.FC = () => {
  const [loading, setLoading] = useState(false);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState({ type: '', text: '' });
  const [prediction, setPrediction] = useState<{ placement_probability: number, salary_range: string } | null>(null);
  const [profile, setProfile] = useState<ProfileData>({
    name: '', roll_number: '', department: '', batch_year: '',
    cgpa: '', tenth_percentage: '', twelfth_percentage: '', backlogs: 0,
  });

  useEffect(() => { fetchProfile(); }, []);

  const fetchProfile = async () => {
    setLoading(true);
    try {
      const res = await api.get('/students/profile');
      setProfile(res.data);
      if (res.data.student_id) {
        try {
          const predRes = await api.get(`/predictions/student/${res.data.student_id}`);
          setPrediction(predRes.data);
        } catch (e) {
          console.error("Prediction fetch failed", e);
        }
      }
    } catch (e) { console.error(e); }
    finally { setLoading(false); }
  };

  const handleSave = async () => {
    setSaving(true); setMessage({ type: '', text: '' });
    try {
      await api.put('/students/profile', profile);
      setMessage({ type: 'success', text: 'Profile updated!' });
    } catch { setMessage({ type: 'error', text: 'Failed to update.' }); }
    finally { setSaving(false); }
  };

  const set = (k: keyof ProfileData) => (e: React.ChangeEvent<HTMLInputElement>) =>
    setProfile(p => ({ ...p, [k]: e.target.value }));

  if (loading) return <Box sx={{ display: 'flex', justifyContent: 'center', mt: 10 }}><CircularProgress /></Box>;

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontWeight: 'bold' }}>My Profile</Typography>
      <Grid container spacing={4}>
        <Grid item xs={12} md={4}>
          <Paper elevation={0} sx={{ p: 4, textAlign: 'center', borderRadius: 2, border: '1px solid #e0e0e0' }}>
            <Avatar sx={{ width: 120, height: 120, mx: 'auto', mb: 2, bgcolor: 'primary.main', fontSize: '3rem' }}>
              {profile.name?.charAt(0) || 'U'}
            </Avatar>
            <Typography variant="h5" sx={{ fontWeight: 'bold' }}>{profile.name || '—'}</Typography>
            <Typography color="text.secondary">{profile.roll_number || 'Roll Number'}</Typography>
            <Chip label={profile.department || 'Department'} color="primary" variant="outlined" sx={{ mt: 1 }} />
            <Divider sx={{ my: 3 }} />
            <Button variant="outlined" startIcon={<CloudUploadIcon />} fullWidth>Upload Resume</Button>
            <Typography variant="caption" color="text.secondary">PDF/DOCX max 5MB</Typography>
          </Paper>
        </Grid>

        <Grid item xs={12} md={8}>
          <Paper elevation={0} sx={{ p: 4, borderRadius: 2, border: '1px solid #e0e0e0' }}>
            <Typography variant="h6" sx={{ mb: 3, fontWeight: 'bold', display: 'flex', alignItems: 'center', gap: 1 }}>
              <EditIcon fontSize="small" /> Academic Details
            </Typography>
            {message.text && <Alert severity={message.type as any} sx={{ mb: 3 }}>{message.text}</Alert>}
            <Grid container spacing={3}>
              {[
                { label: 'Full Name', key: 'name', xs: 12, sm: 6 },
                { label: 'Roll Number', key: 'roll_number', xs: 12, sm: 6 },
                { label: 'Department', key: 'department', xs: 12, sm: 6 },
                { label: 'Batch Year', key: 'batch_year', xs: 12, sm: 6 },
                { label: 'CGPA', key: 'cgpa', xs: 12, sm: 4, type: 'number' },
                { label: '10th %', key: 'tenth_percentage', xs: 12, sm: 4, type: 'number' },
                { label: '12th %', key: 'twelfth_percentage', xs: 12, sm: 4, type: 'number' },
              ].map(({ label, key, xs, sm, type }) => (
                <Grid item xs={xs} sm={sm} key={key}>
                  <TextField fullWidth label={label} type={type || 'text'}
                    value={(profile as any)[key] || ''}
                    onChange={set(key as keyof ProfileData)} />
                </Grid>
              ))}
            </Grid>
            <Box sx={{ mt: 4, display: 'flex', justifyContent: 'flex-end' }}>
              <Button variant="contained" startIcon={saving ? <CircularProgress size={20} color="inherit" /> : <SaveIcon />}
                onClick={handleSave} disabled={saving} size="large">Save Changes</Button>
            </Box>
          </Paper>

          {prediction && (
            <Paper elevation={0} sx={{ p: 4, mt: 4, borderRadius: 2, border: '1px solid #e0e0e0', bgcolor: 'primary.main', color: 'primary.contrastText' }}>
              <Typography variant="h6" sx={{ mb: 2, fontWeight: 'bold' }}>
                AI Placement Insights
              </Typography>
              <Grid container spacing={2}>
                <Grid item xs={6}>
                  <Typography variant="subtitle2" sx={{ opacity: 0.8 }}>Placement Probability</Typography>
                  <Typography variant="h4" sx={{ fontWeight: 'bold' }}>{prediction.placement_probability}%</Typography>
                </Grid>
                <Grid item xs={6}>
                  <Typography variant="subtitle2" sx={{ opacity: 0.8 }}>Expected Salary Range</Typography>
                  <Typography variant="h4" sx={{ fontWeight: 'bold' }}>{prediction.salary_range}</Typography>
                </Grid>
              </Grid>
            </Paper>
          )}
        </Grid>
      </Grid>
    </Box>
  );
};

export default Profile;
