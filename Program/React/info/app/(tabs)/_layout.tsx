import { Tabs } from 'expo-router';
import React from 'react';

import { HapticTab } from '@/components/haptic-tab';
import {Ionicons} from '@expo/vector-icons';

export default function TabLayout() {

  return (
    <Tabs
      screenOptions={{
        headerShown: true,
        tabBarButton: HapticTab,
        headerTitleAlign: 'left',
        tabBarActiveTintColor: '#162E93',
        tabBarInactiveTintColor: 'gray',
        headerTitleStyle: {
          color: '#162E93',
          fontSize: 20,
          fontFamily: 'PoppinsBold',
        },
        headerLeft:()=>{
          return <Ionicons name="menu-outline" size={28} color='#162E93' style={{marginLeft: 15, marginRight:15}} />
        },
        headerRight:()=>{
          return <Ionicons name="settings-outline" size={28} color='#162E93' style={{marginRight: 15}} />
        }
      }}>
      <Tabs.Screen
        name="home/home"
        options={{
          title: 'Home',
          headerTitle: 'Portfolio',
          tabBarIcon: ({ color }) => <Ionicons name="home-outline" size={28} color={color} />,
        }}
      />
      <Tabs.Screen
        name="skill/skill"
        options={{
          title: 'Skills',
          tabBarIcon: ({ color }) => <Ionicons name="construct-outline" size={28} color={color} />,
        }}
      />
      <Tabs.Screen
        name = "contact/contact"
        options={{
          title: 'Contact',
          tabBarIcon: ({ color }) => <Ionicons name="call-outline" size={28} color={color} />,
        }}
      />
      <Tabs.Screen
        name = "about/about"
        options = {{
          title : 'About',
          tabBarIcon : ({color}) => <Ionicons name="person-outline" size = {28} color={color} />
        }}
      />
    </Tabs>
  );
}
