import React, { useState, useEffect } from 'react';
import { 
  AppBar, 
  Toolbar, 
  Typography, 
  IconButton, 
  Avatar, 
  Box,
  Badge,
  Tooltip,
  Menu,
  MenuItem
} from '@mui/material';
import { 
  Notifications as NotificationsIcon, 
  Settings as SettingsIcon
} from '@mui/icons-material';
import { useSelector } from 'react-redux';
import { RootState } from '../../store';
import api from '../../services/api';

const Header: React.FC = () => {
  const { user } = useSelector((state: RootState) => state.auth);
  const [notifications, setNotifications] = useState<any[]>([]);
  const [anchorEl, setAnchorEl] = useState<null | HTMLElement>(null);

  useEffect(() => {
    if (user) {
      fetchNotifications();
    }
  }, [user]);

  const fetchNotifications = async () => {
    try {
      const res = await api.get('/notifications');
      setNotifications(res.data);
    } catch (e) {
      console.error(e);
    }
  };

  const handleOpen = (event: React.MouseEvent<HTMLElement>) => {
    setAnchorEl(event.currentTarget);
  };

  const handleClose = () => {
    setAnchorEl(null);
  };

  const markRead = async (id: number) => {
    try {
      await api.put(`/notifications/${id}/read`);
      setNotifications(notifications.map(n => n.id === id ? { ...n, is_read: true } : n));
    } catch (e) {
      console.error(e);
    }
  };

  const unreadCount = notifications.filter(n => !n.is_read).length;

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
            <IconButton color="inherit" onClick={handleOpen}>
              <Badge badgeContent={unreadCount} color="error">
                <NotificationsIcon />
              </Badge>
            </IconButton>
          </Tooltip>
          <Menu
            anchorEl={anchorEl}
            open={Boolean(anchorEl)}
            onClose={handleClose}
            PaperProps={{ style: { maxHeight: 300, width: '300px' } }}
          >
            {notifications.length === 0 ? (
              <MenuItem>No notifications</MenuItem>
            ) : (
              notifications.map((notif: any) => (
                <MenuItem 
                  key={notif.id} 
                  onClick={() => markRead(notif.id)}
                  sx={{ 
                    whiteSpace: 'normal', 
                    bgcolor: notif.is_read ? 'transparent' : 'rgba(25, 118, 210, 0.08)',
                    borderBottom: '1px solid #f0f0f0'
                  }}
                >
                  <Typography variant="body2" sx={{ fontWeight: notif.is_read ? 'normal' : 'bold' }}>
                    {notif.message}
                  </Typography>
                </MenuItem>
              ))
            )}
          </Menu>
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
