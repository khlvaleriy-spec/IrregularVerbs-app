import { fireEvent, render, screen } from '@testing-library/react-native';
import DictionaryScreen from '../app/dictionary';

jest.mock('expo-speech', () => ({ speak: jest.fn(), stop: jest.fn() }));

describe('Dictionary screen', () => {
  it('filters by search and shows the American note for get', async () => {
    await render(<DictionaryScreen />);
    fireEvent.changeText(screen.getByLabelText('Поиск по словарю'), 'gotten');
    fireEvent.press(await screen.findByText(/get — got — got/));
    expect(await screen.findByTestId('us-note-get')).toBeTruthy();
    expect(screen.getByText(/We have gotten lost again/)).toBeTruthy();
  });
});
