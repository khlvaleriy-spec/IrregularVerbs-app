import { ScrollView, StyleSheet, Text, View } from 'react-native';
import { AREAS, buildLevels } from '../domain/verbs';
import { colors } from '../ui/theme';

const LEVELS = buildLevels();

/** Map: four coloured lines (areas), each with stations (levels). The game itself comes in stage 4. */
export default function MapScreen() {
  return (
    <ScrollView contentContainerStyle={styles.wrap}>
      {AREAS.map((area) => {
        const levels = LEVELS.filter((l) => l.area === area.id);
        return (
          <View key={area.id} style={styles.area} testID={`area-${area.id}`}>
            <Text style={styles.h}>
              <Text style={{ color: colors[area.id] }}>● </Text>
              {area.name}
            </Text>
            <Text style={styles.hint}>
              {area.hint} · {levels.reduce((n, l) => n + l.verbs.length, 0)} глаголов
            </Text>
            {levels.map((l) => (
              <View key={l.id} style={styles.stop}>
                <View style={[styles.ring, { borderColor: colors[area.id] }]}>
                  <Text style={styles.ringText}>{l.n}</Text>
                </View>
                <Text style={styles.words} numberOfLines={1}>
                  {l.verbs.map((v) => v.base).join(', ')}
                </Text>
              </View>
            ))}
          </View>
        );
      })}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  wrap: { padding: 16, gap: 20, backgroundColor: colors.bg },
  area: { gap: 8 },
  h: { fontSize: 18, fontWeight: '800', color: colors.ink },
  hint: { color: colors.mute },
  stop: { flexDirection: 'row', alignItems: 'center', gap: 12, minHeight: 48 },
  ring: {
    width: 40,
    height: 40,
    borderRadius: 20,
    borderWidth: 6,
    alignItems: 'center',
    justifyContent: 'center',
  },
  ringText: { fontWeight: '800', fontSize: 13 },
  words: { flex: 1, color: colors.ink },
});
