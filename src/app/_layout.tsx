import { Tabs } from 'expo-router/js-tabs';
import { StatusBar } from 'expo-status-bar';
import { colors } from '../ui/theme';

export default function RootLayout() {
  return (
    <>
      <StatusBar style="dark" />
      <Tabs
        screenOptions={{
          tabBarActiveTintColor: colors.ink,
          tabBarInactiveTintColor: colors.mute,
          tabBarIconStyle: { display: 'none' },
          tabBarLabelStyle: { fontSize: 15, fontWeight: '600' },
        }}
      >
        <Tabs.Screen name="index" options={{ title: 'Карта' }} />
        <Tabs.Screen name="review" options={{ title: 'Повторение' }} />
        <Tabs.Screen name="dictionary" options={{ title: 'Словарь' }} />
      </Tabs>
    </>
  );
}
