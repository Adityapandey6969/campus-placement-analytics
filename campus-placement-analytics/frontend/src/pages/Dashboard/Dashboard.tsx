import React from 'react';
import { 
  Typography, 
  Grid, 
  Paper, 
  Box,
  Card,
  CardContent,
  CardHeader,
  Divider,
  List,
  ListItem,
  ListItemText
} from '@mui/material';
import { TrendingUp, People, Business, WorkOutline } from '@mui/icons-material';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  PointElement,
  LineElement,
} from 'chart.js';
import { Bar, Line } from 'react-chartjs-2';

ChartJS.register(CategoryScale, LinearScale, BarElement, PointElement, LineElement, Title, Tooltip, Legend);

const Dashboard: React.FC = () => {
  const stats = [
    { title: 'Total Placements', value: '450', icon: <TrendingUp color="primary" />, color: '#e3f2fd' },
    { title: 'Total Students',   value: '620', icon: <People color="secondary" />,   color: '#f3e5f5' },
    { title: 'Active Companies', value: '85',  icon: <Business sx={{ color: '#ff9800' }} />, color: '#fff3e0' },
    { title: 'Job Openings',     value: '120', icon: <WorkOutline sx={{ color: '#4caf50' }} />, color: '#e8f5e9' },
  ];

  const barData = {
    labels: ['2020', '2021', '2022', '2023', '2024'],
    datasets: [{ label: 'Placements', data: [320, 380, 410, 440, 450], backgroundColor: 'rgba(25,118,210,0.6)' }],
  };

  const lineData = {
    labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    datasets: [{ label: 'Avg Salary (LPA)', data: [12, 14, 13, 15, 18, 21], borderColor: 'rgb(75,192,192)', tension: 0.3 }],
  };

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontWeight: 'bold' }}>
        Placement Analytics Overview
      </Typography>

      <Grid container spacing={3} sx={{ mb: 4 }}>
        {stats.map((stat) => (
          <Grid item xs={12} sm={6} md={3} key={stat.title}>
            <Paper elevation={0} sx={{ p: 3, borderRadius: 2, backgroundColor: stat.color, display: 'flex', alignItems: 'center', gap: 2 }}>
              <Box sx={{ p: 1.5, borderRadius: '50%', backgroundColor: 'rgba(255,255,255,0.7)', display: 'flex' }}>
                {stat.icon}
              </Box>
              <Box>
                <Typography variant="h5" sx={{ fontWeight: 'bold' }}>{stat.value}</Typography>
                <Typography variant="body2" color="text.secondary">{stat.title}</Typography>
              </Box>
            </Paper>
          </Grid>
        ))}
      </Grid>

      <Grid container spacing={3}>
        <Grid item xs={12} md={6}>
          <Card elevation={0} sx={{ borderRadius: 2, border: '1px solid #e0e0e0' }}>
            <CardHeader title="Yearly Placements" />
            <Divider />
            <CardContent sx={{ height: 300 }}>
              <Bar data={barData} options={{ maintainAspectRatio: false }} />
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} md={6}>
          <Card elevation={0} sx={{ borderRadius: 2, border: '1px solid #e0e0e0' }}>
            <CardHeader title="Average Package Trend" />
            <Divider />
            <CardContent sx={{ height: 300 }}>
              <Line data={lineData} options={{ maintainAspectRatio: false }} />
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} md={4}>
          <Card elevation={0} sx={{ borderRadius: 2, border: '1px solid #e0e0e0' }}>
            <CardHeader title="Top Hiring Companies" />
            <Divider />
            <CardContent>
              <List>
                {['Google', 'Microsoft', 'Amazon', 'TCS', 'Infosys'].map((c, i) => (
                  <ListItem key={i} divider={i !== 4} sx={{ px: 0 }}>
                    <ListItemText primary={c} secondary={`${15 + i * 5} offers`} />
                  </ListItem>
                ))}
              </List>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

export default Dashboard;
