import React from 'react';
import { 
  AppBar, 
  Toolbar, 
  Typography, 
  IconButton, 
  Avatar, 
  Box,
  Badge,
  Tooltip
} from '@mui/material';
import { 
  Notifications as NotificationsIcon, 
  Settings as SettingsIcon,
  Menu as MenuIcon
} from '@mui/icons-material';
import { useSelector } from 'react-redux';
import { RootState } from '../../store';

const Header: React.FC = () => {
  const { user } = useSelector((state: RootState) => state.auth);

  return (
    <AppBar 
      position="fixed" 
      elevation={0}
      sx={{ 
        width: `calc(100% - 260px)`, 
        ml: `260px`,
        backgroundColor: 'rgba(255, 255, 255, 0.8)',
        backdropFilter: 'blur(8px)',
        color: 'text.primary',
        borderBottom: '1px solid #e0e0e0'
      }}
    >
      <Toolbar>
        <Box sx={{ flexGrow: 1 }} />
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
          <Tooltip title="Notifications">
            <IconButton color="inherit">
              <Badge badgeContent={4} color="error">
                <NotificationsIcon />
              </Badge>
            </IconButton>
          </Tooltip>
          <Tooltip title="Settings">
            <IconButton color="inherit">
              <SettingsIcon />
            </IconButton>
          </Tooltip>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, ml: 1 }}>
            <Box sx={{ textAlign: 'right' }}>
              <Typography variant="body2" sx={{ fontWeight: 'bold' }}>
                {user?.email || 'User'}
              </Typography>
              <Typography variant="caption" color="text.secondary">
                {user?.role || 'Role'}
              </Typography>
            </Box>
            <Avatar sx={{ bgcolor: 'primary.main', width: 35, height: 35 }}>
              {user?.email?.charAt(0).toUpperCase() || 'U'}
            </Avatar>
          </Box>
        </Box>
      </Toolbar>
    </AppBar>
  );
};

export default Header;
