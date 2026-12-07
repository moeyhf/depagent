[Feature]: add /btw side question flow for Claude Code
## Feature Description

Add a `/btw` side question flow for Claude Code conversations, including overlay entry, sendbox integration, and side-question execution handling.

## User Flow

1. Open a Claude Code conversation
2. Trigger the `/btw` command from the chat input flow
3. Enter a side question in the BTW overlay
4. Submit the side question
5. Observe the side question execute without disrupting the main conversation flow

## Scope

The `/btw` flow is only intended for Claude Code at this stage. It should not be exposed for non-Claude-Code conversation paths.

## Implementation Notes

The change adds the BTW overlay and command wiring in the renderer, connects the execution path through the conversation bridge, and introduces a `toolsRequired` result state for cases where tools run but no final text is produced.

## Affected Files (fixed in #1818)

- `src/common/adapter/ipcBridge.ts`
- `src/common/chat/sideQuestion.ts`
- `src/common/chat/slash/types.ts`
- `src/process/bridge/conversationBridge.ts`
- `src/process/bridge/services/ConversationSideQuestionService.ts`
- `src/renderer/components/chat/BtwOverlay/*`
- `src/renderer/components/chat/sendbox.tsx`
- `src/renderer/hooks/chat/useSlashCommandController.ts`
- `src/renderer/pages/conversation/platforms/*SendBox.tsx`
- `src/renderer/services/i18n/locales/*/conversation.json`
- `tests/unit/btwOverlay.dom.test.tsx`
- `tests/unit/process/bridge/conversationSideQuestionService.test.ts`
- `tests/unit/sendboxBtw.dom.test.tsx`
- `tests/unit/slashCommandController.test.tsx`

## Diff

`+1620 −20` across 28 files
