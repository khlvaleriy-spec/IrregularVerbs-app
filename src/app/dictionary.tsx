import { useState } from 'react';
import { FlatList, Pressable, StyleSheet, Text, TextInput, View } from 'react-native';
import * as Speech from 'expo-speech';
import { searchVerbs, type Verb } from '../domain/verbs';
import { UsNote, UsTag } from '../ui/UsBadge';
import { colors } from '../ui/theme';

function say(v: Verb) {
  Speech.stop();
  Speech.speak(`${v.base}. ${v.past[0]}. ${v.participle[0]}`, { language: 'en-GB', rate: 0.9 });
}

function Row({ verb }: { verb: Verb }) {
  const [open, setOpen] = useState(false);
  return (
    <View style={styles.row}>
      <Pressable
        onPress={() => setOpen((o) => !o)}
        accessibilityRole="button"
        accessibilityState={{ expanded: open }}
        style={styles.head}
      >
        <Text style={styles.trip}>
          {verb.base} — {verb.past.join('/')} — {verb.participle.join('/')}
        </Text>
        <Text style={styles.ru}>
          {verb.usNote ? <UsTag /> : null} {verb.ru}
        </Text>
      </Pressable>
      {open ? (
        <View style={styles.body}>
          <Pressable onPress={() => say(verb)} accessibilityRole="button">
            <Text style={styles.link}>Послушать</Text>
          </Pressable>
          {verb.note ? <Text style={styles.note}>{verb.note}</Text> : null}
          <UsNote verb={verb} />
          {verb.examples?.map((e) => (
            <View key={e.en} style={styles.ex}>
              <Text style={styles.exEn}>{e.en}</Text>
              <Text style={styles.note}>
                {e.ru} · {e.form === 'past' ? 'V2' : 'V3'}
                {e.ukus?.length ? `\n${e.ukus.map((w) => `${w.uk} — в США ${w.us}`).join(', ')}` : ''}
              </Text>
            </View>
          ))}
        </View>
      ) : null}
    </View>
  );
}

export default function DictionaryScreen() {
  const [q, setQ] = useState('');
  const list = searchVerbs(q);
  return (
    <View style={styles.wrap}>
      <TextInput
        value={q}
        onChangeText={setQ}
        placeholder="Поиск: go, ушёл, идти…"
        accessibilityLabel="Поиск по словарю"
        autoCapitalize="none"
        autoCorrect={false}
        style={styles.search}
      />
      <Text style={styles.note}>
        {list.length} · британский английский, отличия американского помечены «США»
      </Text>
      <FlatList data={list} keyExtractor={(v) => v.id} renderItem={({ item }) => <Row verb={item} />} />
    </View>
  );
}

const styles = StyleSheet.create({
  wrap: { flex: 1, padding: 16, gap: 8, backgroundColor: colors.bg },
  search: {
    borderWidth: 2,
    borderColor: colors.line,
    borderRadius: 14,
    padding: 12,
    fontSize: 16,
    color: colors.ink,
  },
  row: { borderBottomWidth: 1, borderBottomColor: colors.line, paddingVertical: 12 },
  head: { gap: 2, minHeight: 44 },
  trip: { fontSize: 17, fontWeight: '800', color: colors.ink },
  ru: { color: colors.mute },
  body: { marginTop: 8, gap: 6 },
  link: { color: colors.ABB, fontWeight: '700', paddingVertical: 6 },
  note: { color: colors.mute, fontSize: 14 },
  ex: { borderLeftWidth: 3, borderLeftColor: colors.line, paddingLeft: 10 },
  exEn: { fontSize: 16, color: colors.ink },
});
