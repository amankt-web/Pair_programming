import { configureStore, createSlice, PayloadAction } from '@reduxjs/toolkit'

interface EditorState {
  roomId: string | null
  code: string
}

const initialState: EditorState = { roomId: null, code: '' }

const slice = createSlice({
  name: 'editor',
  initialState,
  reducers: {
    setRoom(state, action: PayloadAction<string>) { state.roomId = action.payload },
    setCode(state, action: PayloadAction<string>) { state.code = action.payload },
  }
})

export const { setRoom, setCode } = slice.actions

export const store = configureStore({
  reducer: { editor: slice.reducer }
})

export type RootState = ReturnType<typeof store.getState>
export type AppDispatch = typeof store.dispatch
