import React, { useState, useEffect } from 'react';
import {
  Typography, Box, Grid, Card, CardContent, Avatar, Button, Chip, CircularProgress
} from '@mui/material';
import { Language as WebIcon, Business as BusinessIcon } from '@mui/icons-material';
import api from '../../services/api';

const Companies: React.FC = () => {
  const [companies, setCompanies] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setLoading(true);
    api.get('/companies/').then(r => setCompanies(r.data)).catch(console.error).finally(() => setLoading(false));
  }, []);

  const tierColor = (tier: string) => tier === 'tier1' ? 'error' : tier === 'tier2' ? 'warning' : 'info';

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontWeight: 'bold' }}>Partner Companies</Typography>
      {loading ? (
        <Box sx={{ display: 'flex', justifyContent: 'center', mt: 10 }}><CircularProgress /></Box>
      ) : (
        <Grid container spacing={3}>
          {companies.map(c => (
            <Grid item xs={12} sm={6} md={4} key={c.company_id}>
              <Card elevation={0} sx={{ borderRadius: 2, border: '1px solid #e0e0e0', textAlign: 'center', p: 2 }}>
                <Avatar sx={{ width: 80, height: 80, mx: 'auto', mb: 2, bgcolor: 'secondary.light' }}>
                  <BusinessIcon sx={{ fontSize: 40 }} />
                </Avatar>
                <CardContent>
                  <Typography variant="h6" sx={{ fontWeight: 'bold' }}>{c.name}</Typography>
                  <Typography variant="body2" color="text.secondary" gutterBottom>{c.industry || 'Tech'}</Typography>
                  <Chip label={(c.tier || 'tier3').toUpperCase()} size="small" color={tierColor(c.tier) as any} sx={{ mt: 1 }} />
                  <Box sx={{ mt: 3, display: 'flex', justifyContent: 'center', gap: 1 }}>
                    <Button startIcon={<WebIcon />} size="small" onClick={() => c.website && window.open(c.website, '_blank')} disabled={!c.website}>Website</Button>
                    <Button variant="outlined" size="small">View Jobs</Button>
                  </Box>
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>
      )}
    </Box>
  );
};

export default Companies;
