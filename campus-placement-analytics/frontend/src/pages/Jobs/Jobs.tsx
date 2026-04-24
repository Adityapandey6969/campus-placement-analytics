import React, { useState, useEffect } from 'react';
import {
  Typography, Box, Grid, Card, CardContent, CardActions, Button,
  Chip, TextField, InputAdornment, CircularProgress, Divider, MenuItem, Select
} from '@mui/material';
import { Search as SearchIcon, Business as BusinessIcon, Payments as SalaryIcon } from '@mui/icons-material';
import api from '../../services/api';

const Jobs: React.FC = () => {
  const [jobs, setJobs] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState('all');

  useEffect(() => {
    setLoading(true);
    api.get('/jobs/').then(r => setJobs(r.data)).catch(console.error).finally(() => setLoading(false));
  }, []);

  const filtered = jobs.filter(j => {
    const matchSearch = j.role?.toLowerCase().includes(search.toLowerCase());
    const matchStatus = statusFilter === 'all' || j.status === statusFilter;
    return matchSearch && matchStatus;
  });

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Typography variant="h4" sx={{ fontWeight: 'bold' }}>Available Jobs</Typography>
        <Box sx={{ display: 'flex', gap: 2 }}>
          <TextField size="small" placeholder="Search roles…" value={search} onChange={e => setSearch(e.target.value)}
            sx={{ width: 280, bgcolor: 'white' }}
            InputProps={{ startAdornment: <InputAdornment position="start"><SearchIcon color="action" /></InputAdornment> }} />
          <Select
            size="small"
            value={statusFilter}
            onChange={(e) => setStatusFilter(e.target.value)}
            sx={{ width: 150, bgcolor: 'white' }}
          >
            <MenuItem value="all">All Statuses</MenuItem>
            <MenuItem value="open">Open</MenuItem>
            <MenuItem value="closed">Closed</MenuItem>
          </Select>
        </Box>
      </Box>

      {loading ? (
        <Box sx={{ display: 'flex', justifyContent: 'center', mt: 10 }}><CircularProgress /></Box>
      ) : (
        <Grid container spacing={3}>
          {filtered.length === 0 && (
            <Grid item xs={12}><Typography align="center" color="text.secondary">No jobs found.</Typography></Grid>
          )}
          {filtered.map(job => (
            <Grid item xs={12} md={6} lg={4} key={job.job_id}>
              <Card elevation={0} sx={{ borderRadius: 2, border: '1px solid #e0e0e0', height: '100%', display: 'flex', flexDirection: 'column' }}>
                <CardContent sx={{ flexGrow: 1 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
                    <Typography variant="h6" sx={{ fontWeight: 'bold' }}>{job.role}</Typography>
                    <Chip label="Full-time" size="small" color="primary" variant="outlined" />
                  </Box>
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1, color: 'text.secondary' }}>
                    <BusinessIcon fontSize="small" />
                    <Typography variant="body2">Company #{job.company_id}</Typography>
                  </Box>
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2, color: 'text.secondary' }}>
                    <SalaryIcon fontSize="small" />
                    <Typography variant="body2">{job.ctc_min}–{job.ctc_max} LPA</Typography>
                  </Box>
                  <Box sx={{ mb: 2, display: 'flex', flexWrap: 'wrap', gap: 0.5 }}>
                    {job.required_skills?.split(',').map((s: string) => (
                      <Chip key={s} label={s.trim()} size="small" />
                    ))}
                  </Box>
                  {job.application_deadline && (
                    <Typography variant="caption" color="error">
                      Deadline: {new Date(job.application_deadline).toLocaleDateString()}
                    </Typography>
                  )}
                </CardContent>
                <Divider />
                <CardActions sx={{ p: 2 }}>
                  <Button fullWidth variant="contained" disableElevation>Apply Now</Button>
                </CardActions>
              </Card>
            </Grid>
          ))}
        </Grid>
      )}
    </Box>
  );
};

export default Jobs;
