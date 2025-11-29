import React, { useEffect, useRef, useState } from 'react'
import { useSelector, useDispatch } from 'react-redux'
import { RootState, setCode, setRoom } from './store'
import { VITE_API_BASE } from './VITE_API_BASE'

const API_BASE = VITE_API_BASE ?? ''

export default function App(){
  const dispatch = useDispatch()
  const roomId = useSelector((s: RootState) => s.editor.roomId)
  const code = useSelector((s: RootState) => s.editor.code)
  const [status, setStatus] = useState('idle')
  const [suggestion, setSuggestion] = useState('')
  const wsRef = useRef<WebSocket | null>(null)
  const textareaRef = useRef<HTMLTextAreaElement | null>(null)

  useEffect(() => {
    return () => {
      if(wsRef.current) wsRef.current.close()
    }
  }, [])

  async function createRoom(){
    const res = await fetch(API_BASE + '/rooms', { method: 'POST' })
    const j = await res.json()
    dispatch(setRoom(j.roomId))
    setStatus('room created ' + j.roomId)
  }

  function connectToRoom(rid?: string){
    const id = rid ?? roomId
    if(!id) return alert('create/join a room first')
    dispatch(setRoom(id))
    const url = (location.protocol === 'https:' ? 'wss' : 'ws') + '://' + location.host + '/ws/' + id
    const ws = new WebSocket(url)
    wsRef.current = ws
    ws.onopen = () => { setStatus('connected to ' + id); ws.send(JSON.stringify({type:'init'})) }
    ws.onmessage = (ev) => {
      const msg = JSON.parse(ev.data)
      if(msg.type === 'code_state') {
        dispatch(setCode(msg.code || ''))
      } else if(msg.type === 'code_update') {
        dispatch(setCode(msg.code || ''))
      }
    }
    ws.onclose = () => setStatus('disconnected')
  }

  // send code updates
  let typingTimer: any = null
  function onInput(e: React.FormEvent<HTMLTextAreaElement>){
    const val = (e.target as HTMLTextAreaElement).value
    dispatch(setCode(val))
    clearTimeout(typingTimer)
    typingTimer = setTimeout(() => {
      if(wsRef.current && wsRef.current.readyState === WebSocket.OPEN){
        wsRef.current.send(JSON.stringify({ type:'code_update', code: val, cursor: textareaRef.current?.selectionStart ?? 0 }))
      }
      triggerAutocomplete()
    }, 250)
  }

  let acTimer: any = null
  async function triggerAutocomplete(){
    clearTimeout(acTimer)
    acTimer = setTimeout(async () => {
      try{
        const res = await fetch(API_BASE + '/autocomplete/', {
          method: 'POST', headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ code, cursorPosition: textareaRef.current?.selectionStart ?? 0, language: 'python' })
        })
        const j = await res.json()
        setSuggestion(j.suggestion || '')
      }catch(e){
        setSuggestion('')
      }
    }, 600)
  }

  return (
    <div style={{height:'100vh', display:'flex', flexDirection:'column'}}>
      <div style={{padding:12, background:'#0b1226', color:'#fff', display:'flex', gap:8, alignItems:'center'}}>
        <button onClick={createRoom}>Create Room</button>
        <input placeholder="room id" value={roomId ?? ''} onChange={(e)=> dispatch(setRoom(e.target.value))} />
        <button onClick={()=> connectToRoom()}>Join Room</button>
        <span>{status}</span>
      </div>
      <div style={{flex:1, position:'relative'}}>
        <textarea ref={textareaRef} value={code} onChange={onInput} style={{width:'100%', height:'100%', fontFamily:'monospace', fontSize:14, padding:12}} />
        {suggestion ? (<div style={{position:'absolute', right:12, bottom:12, background:'#fff', padding:8, borderRadius:6, boxShadow:'0 2px 6px rgba(0,0,0,.15)'}}>{suggestion}</div>) : null}
      </div>
    </div>
  )
}
