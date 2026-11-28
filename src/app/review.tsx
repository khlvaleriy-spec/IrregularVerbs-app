import { StyleSheet, Text, View } from 'react-native';
import { INTERVAL_DAYS } from '../domain/leitner';
import { colors } from '../ui/theme';

/** Daily review. Progress storage (SQLite) arrives in stage 4; until then the screen explains the rule. */
export default function ReviewScreen() {
  return (
    <View style={styles.wrap}>
      <Text style={styles.h}>Повторение дня</Text>
      <Text style={styles.p}>
        Верный ответ откладывает глагол на {INTERVAL_DAYS.join(', ')} дней. Ошибка возвращает его на завтра.
      </Text>
      <Text style={styles.p}>Пройдите первый уровень на карте, и глаголы появятся здесь.</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  wrap: { flex: 1, padding: 16, gap: 10, backgroundColor: colors.bg },
  h: { fontSize: 18, fontWeight: '800', color: colors.ink },
  p: { fontSize: 16, color: colors.mute, lineHeight: 22 },
});
