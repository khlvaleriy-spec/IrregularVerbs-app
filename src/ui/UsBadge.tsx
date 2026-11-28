import { StyleSheet, Text, View } from 'react-native';
import type { Verb } from '../domain/verbs';
import { colors } from './theme';

export function UsTag() {
  return (
    <Text style={styles.tag} accessibilityLabel="Американский вариант">
      США
    </Text>
  );
}

/** Explains how American usage differs from British for a verb. Renders nothing if there is no difference. */
export function UsNote({ verb }: { verb: Verb }) {
  if (!verb.usNote) return null;
  return (
    <View style={styles.box} testID={`us-note-${verb.id}`}>
      <Text style={styles.text}>
        <UsTag /> {verb.usNote}
      </Text>
      {verb.usExample ? (
        <Text style={styles.text}>
          <Text style={styles.ex}>{verb.usExample.en}</Text> — {verb.usExample.ru}
        </Text>
      ) : null}
    </View>
  );
}

const styles = StyleSheet.create({
  tag: {
    backgroundColor: colors.us,
    color: '#1b1300',
    fontWeight: '800',
    fontSize: 12,
    paddingHorizontal: 6,
    borderRadius: 6,
    overflow: 'hidden',
  },
  box: {
    marginTop: 8,
    padding: 10,
    borderLeftWidth: 4,
    borderLeftColor: colors.us,
    backgroundColor: colors.usSoft,
    borderRadius: 10,
    gap: 4,
  },
  text: { fontSize: 15, color: colors.ink, lineHeight: 21 },
  ex: { fontStyle: 'italic' },
});
