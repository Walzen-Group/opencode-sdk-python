# Hand-maintained fork of the Stainless-era opencode SDK. Generated code was replaced by manual maintenance; see CONTRIBUTING.md.

from __future__ import annotations

from .pty import Pty as Pty
from .file import File as File
from .part import (
    Part as Part,
    FilePart as FilePart,
    TextPart as TextPart,
    ToolPart as ToolPart,
    AgentPart as AgentPart,
    PatchPart as PatchPart,
    RetryPart as RetryPart,
    PartUnknown as PartUnknown,
    SubtaskPart as SubtaskPart,
    SnapshotPart as SnapshotPart,
    ReasoningPart as ReasoningPart,
    StepStartPart as StepStartPart,
    CompactionPart as CompactionPart,
    StepFinishPart as StepFinishPart,
)
from .path import Path as Path
from .todo import Todo as Todo
from .model import Model as Model
from .config import Config as Config
from .shared import (
    APIError as APIError,
    UnknownError as UnknownError,
    ProviderAuthError as ProviderAuthError,
    MessageAbortedError as MessageAbortedError,
    ContextOverflowError as ContextOverflowError,
    StructuredOutputError as StructuredOutputError,
)
from .symbol import Symbol as Symbol
from .command import Command as Command
from .message import Message as Message
from .project import Project as Project
from .session import Session as Session
from .provider import Provider as Provider
from .vcs_info import VcsInfo as VcsInfo
from .worktree import Worktree as Worktree
from .lsp_status import LSPStatus as LSPStatus
from .mcp_status import MCPStatus as MCPStatus
from .file_source import FileSource as FileSource
from .agent_config import AgentConfig as AgentConfig
from .user_message import UserMessage as UserMessage
from .question_info import QuestionInfo as QuestionInfo
from .question_tool import QuestionTool as QuestionTool
from .symbol_source import SymbolSource as SymbolSource
from .vcs_file_diff import VcsFileDiff as VcsFileDiff
from .app_log_params import AppLogParams as AppLogParams
from .mcp_add_params import McpAddParams as McpAddParams
from .auth_set_params import AuthSetParams as AuthSetParams
from .question_option import QuestionOption as QuestionOption
from .resource_source import ResourceSource as ResourceSource
from .vcs_diff_params import VcsDiffParams as VcsDiffParams
from .vcs_file_status import VcsFileStatus as VcsFileStatus
from .app_log_response import AppLogResponse as AppLogResponse
from .file_part_source import FilePartSource as FilePartSource
from .find_text_params import FindTextParams as FindTextParams
from .formatter_status import FormatterStatus as FormatterStatus
from .mcp_add_response import McpAddResponse as McpAddResponse
from .mcp_local_config import McpLocalConfig as McpLocalConfig
from .question_request import QuestionRequest as QuestionRequest
from .tool_list_params import ToolListParams as ToolListParams
from .tool_state_error import ToolStateError as ToolStateError
from .v2_location_info import (
    V2LocationInfo as V2LocationInfo,
    V2LocationInfoProject as V2LocationInfoProject,
)
from .vcs_apply_params import VcsApplyParams as VcsApplyParams
from .addressing_params import AddressingParams as AddressingParams
from .assistant_message import AssistantMessage as AssistantMessage
from .auth_set_response import AuthSetResponse as AuthSetResponse
from .file_source_param import FileSourceParam as FileSourceParam
from .find_files_params import FindFilesParams as FindFilesParams
from .mcp_remote_config import McpRemoteConfig as McpRemoteConfig
from .mcp_status_failed import MCPStatusFailed as MCPStatusFailed
from .permission_config import (
    PermissionConfig as PermissionConfig,
    PermissionRuleConfig as PermissionRuleConfig,
    PermissionActionConfig as PermissionActionConfig,
    PermissionConfigObject as PermissionConfigObject,
)
from .pty_create_params import PtyCreateParams as PtyCreateParams
from .pty_list_response import PtyListResponse as PtyListResponse
from .pty_update_params import PtyUpdateParams as PtyUpdateParams
from .sync_steal_params import SyncStealParams as SyncStealParams
from .tool_ids_response import ToolIDsResponse as ToolIDsResponse
from .v2_fs_find_params import V2FsFindParams as V2FsFindParams
from .v2_fs_list_params import V2FsListParams as V2FsListParams
from .vcs_diff_response import VcsDiffResponse as VcsDiffResponse
from .file_list_response import FileListResponse as FileListResponse
from .find_text_response import FindTextResponse as FindTextResponse
from .permission_request import PermissionRequest as PermissionRequest
from .pty_connect_params import PtyConnectParams as PtyConnectParams
from .snapshot_file_diff import SnapshotFileDiff as SnapshotFileDiff
from .sync_replay_params import SyncReplayParams as SyncReplayParams
from .tool_list_response import (
    ToolListResponse as ToolListResponse,
    ToolListResponseItem as ToolListResponseItem,
)
from .tool_state_pending import ToolStatePending as ToolStatePending
from .tool_state_running import ToolStateRunning as ToolStateRunning
from .tui_publish_params import TuiPublishParams as TuiPublishParams
from .vcs_apply_response import VcsApplyResponse as VcsApplyResponse
from .app_agents_response import AppAgentsResponse as AppAgentsResponse
from .app_skills_response import AppSkillsResponse as AppSkillsResponse
from .event_list_response import EventListResponse as EventListResponse
from .file_content_params import FileContentParams as FileContentParams
from .find_files_response import FindFilesResponse as FindFilesResponse
from .find_symbols_params import FindSymbolsParams as FindSymbolsParams
from .lsp_status_response import LspStatusResponse as LspStatusResponse
from .mcp_status_disabled import MCPStatusDisabled as MCPStatusDisabled
from .mcp_status_response import McpStatusResponse as McpStatusResponse
from .pty_delete_response import PtyDeleteResponse as PtyDeleteResponse
from .pty_shells_response import PtyShellsResponse as PtyShellsResponse
from .session_diff_params import SessionDiffParams as SessionDiffParams
from .session_fork_params import SessionForkParams as SessionForkParams
from .session_init_params import SessionInitParams as SessionInitParams
from .session_list_params import SessionListParams as SessionListParams
from .symbol_source_param import SymbolSourceParam as SymbolSourceParam
from .sync_start_response import SyncStartResponse as SyncStartResponse
from .sync_steal_response import SyncStealResponse as SyncStealResponse
from .v2_fs_find_response import V2FsFindResponse as V2FsFindResponse
from .v2_fs_list_response import V2FsListResponse as V2FsListResponse
from .v2_pty_get_response import V2PtyGetResponse as V2PtyGetResponse
from .vcs_status_response import VcsStatusResponse as VcsStatusResponse
from .auth_remove_response import AuthRemoveResponse as AuthRemoveResponse
from .config_update_params import ConfigUpdateParams as ConfigUpdateParams
from .file_status_response import FileStatusResponse as FileStatusResponse
from .mcp_connect_response import McpConnectResponse as McpConnectResponse
from .mcp_status_connected import MCPStatusConnected as MCPStatusConnected
from .provider_auth_method import ProviderAuthMethod as ProviderAuthMethod
from .pty_connect_response import PtyConnectResponse as PtyConnectResponse
from .session_shell_params import SessionShellParams as SessionShellParams
from .sync_replay_response import SyncReplayResponse as SyncReplayResponse
from .tool_state_completed import ToolStateCompleted as ToolStateCompleted
from .tui_publish_response import TuiPublishResponse as TuiPublishResponse
from .v2_pty_create_params import V2PtyCreateParams as V2PtyCreateParams
from .v2_pty_list_response import V2PtyListResponse as V2PtyListResponse
from .v2_pty_update_params import V2PtyUpdateParams as V2PtyUpdateParams
from .command_list_response import CommandListResponse as CommandListResponse
from .file_content_response import FileContentResponse as FileContentResponse
from .file_part_input_param import FilePartInputParam as FilePartInputParam
from .file_part_source_text import FilePartSourceText as FilePartSourceText
from .find_symbols_response import FindSymbolsResponse as FindSymbolsResponse
from .global_event_response import GlobalEventResponse as GlobalEventResponse
from .global_upgrade_params import GlobalUpgradeParams as GlobalUpgradeParams
from .mcp_status_needs_auth import MCPStatusNeedsAuth as MCPStatusNeedsAuth
from .project_list_response import ProjectListResponse as ProjectListResponse
from .project_update_params import ProjectUpdateParams as ProjectUpdateParams
from .question_reply_params import QuestionReplyParams as QuestionReplyParams
from .resource_source_param import ResourceSourceParam as ResourceSourceParam
from .session_diff_response import SessionDiffResponse as SessionDiffResponse
from .session_init_response import SessionInitResponse as SessionInitResponse
from .session_list_response import SessionListResponse as SessionListResponse
from .session_prompt_params import SessionPromptParams as SessionPromptParams
from .session_revert_params import SessionRevertParams as SessionRevertParams
from .session_todo_response import SessionTodoResponse as SessionTodoResponse
from .session_update_params import SessionUpdateParams as SessionUpdateParams
from .text_part_input_param import TextPartInputParam as TextPartInputParam
from .tui_show_toast_params import TuiShowToastParams as TuiShowToastParams
from .v2_pty_connect_params import V2PtyConnectParams as V2PtyConnectParams
from .worktree_reset_params import WorktreeResetParams as WorktreeResetParams
from .agent_part_input_param import AgentPartInputParam as AgentPartInputParam
from .app_providers_response import AppProvidersResponse as AppProvidersResponse
from .file_part_source_param import FilePartSourceParam as FilePartSourceParam
from .global_health_response import GlobalHealthResponse as GlobalHealthResponse
from .mcp_local_config_param import McpLocalConfigParam as McpLocalConfigParam
from .provider_auth_response import ProviderAuthResponse as ProviderAuthResponse
from .provider_list_response import ProviderListResponse as ProviderListResponse
from .question_list_response import QuestionListResponse as QuestionListResponse
from .session_abort_response import SessionAbortResponse as SessionAbortResponse
from .session_command_params import SessionCommandParams as SessionCommandParams
from .session_shell_response import SessionShellResponse as SessionShellResponse
from .tui_open_help_response import TuiOpenHelpResponse as TuiOpenHelpResponse
from .v2_agent_list_response import V2AgentListResponse as V2AgentListResponse
from .v2_health_get_response import V2HealthGetResponse as V2HealthGetResponse
from .v2_model_list_response import V2ModelListResponse as V2ModelListResponse
from .v2_pty_create_response import V2PtyCreateResponse as V2PtyCreateResponse
from .v2_pty_update_response import V2PtyUpdateResponse as V2PtyUpdateResponse
from .v2_session_list_params import V2SessionListParams as V2SessionListParams
from .v2_skill_list_response import V2SkillListResponse as V2SkillListResponse
from .worktree_create_params import WorktreeCreateParams as WorktreeCreateParams
from .worktree_list_response import WorktreeListResponse as WorktreeListResponse
from .worktree_remove_params import WorktreeRemoveParams as WorktreeRemoveParams
from .global_dispose_response import GlobalDisposeResponse as GlobalDisposeResponse
from .global_upgrade_response import (
    GlobalUpgradeFailure as GlobalUpgradeFailure,
    GlobalUpgradeSuccess as GlobalUpgradeSuccess,
    GlobalUpgradeResponse as GlobalUpgradeResponse,
)
from .mcp_auth_start_response import McpAuthStartResponse as McpAuthStartResponse
from .mcp_disconnect_response import McpDisconnectResponse as McpDisconnectResponse
from .mcp_remote_config_param import McpRemoteConfigParam as McpRemoteConfigParam
from .permission_reply_params import PermissionReplyParams as PermissionReplyParams
from .question_reply_response import QuestionReplyResponse as QuestionReplyResponse
from .session_delete_response import SessionDeleteResponse as SessionDeleteResponse
from .session_messages_params import SessionMessagesParams as SessionMessagesParams
from .session_prompt_response import SessionPromptResponse as SessionPromptResponse
from .session_status_response import SessionStatusResponse as SessionStatusResponse
from .tui_show_toast_response import TuiShowToastResponse as TuiShowToastResponse
from .v2_session_get_response import V2SessionGetResponse as V2SessionGetResponse
from .worktree_reset_response import WorktreeResetResponse as WorktreeResetResponse
from .mcp_auth_callback_params import McpAuthCallbackParams as McpAuthCallbackParams
from .mcp_auth_remove_response import McpAuthRemoveResponse as McpAuthRemoveResponse
from .permission_list_response import PermissionListResponse as PermissionListResponse
from .pty_shells_response_item import PtyShellsResponseItem as PtyShellsResponseItem
from .question_reject_response import QuestionRejectResponse as QuestionRejectResponse
from .session_command_response import SessionCommandResponse as SessionCommandResponse
from .session_summarize_params import SessionSummarizeParams as SessionSummarizeParams
from .subtask_part_input_param import SubtaskPartInputParam as SubtaskPartInputParam
from .sync_history_list_params import SyncHistoryListParams as SyncHistoryListParams
from .tui_append_prompt_params import TuiAppendPromptParams as TuiAppendPromptParams
from .tui_open_models_response import TuiOpenModelsResponse as TuiOpenModelsResponse
from .tui_open_themes_response import TuiOpenThemesResponse as TuiOpenThemesResponse
from .v2_command_list_response import V2CommandListResponse as V2CommandListResponse
from .v2_location_get_response import V2LocationGetResponse as V2LocationGetResponse
from .v2_location_query_params import (
    V2Location as V2Location,
    V2LocationQueryParams as V2LocationQueryParams,
)
from .v2_provider_get_response import V2ProviderGetResponse as V2ProviderGetResponse
from .v2_session_create_params import V2SessionCreateParams as V2SessionCreateParams
from .v2_session_events_params import V2SessionEventsParams as V2SessionEventsParams
from .v2_session_list_response import (
    V2SessionListResponse as V2SessionListResponse,
    V2SessionListResponseCursor as V2SessionListResponseCursor,
)
from .v2_session_prompt_params import V2SessionPromptParams as V2SessionPromptParams
from .worktree_remove_response import WorktreeRemoveResponse as WorktreeRemoveResponse
from .formatter_status_response import FormatterStatusResponse as FormatterStatusResponse
from .instance_dispose_response import InstanceDisposeResponse as InstanceDisposeResponse
from .permission_reply_response import PermissionReplyResponse as PermissionReplyResponse
from .session_children_response import SessionChildrenResponse as SessionChildrenResponse
from .session_messages_response import (
    SessionMessagesResponse as SessionMessagesResponse,
    SessionMessagesResponseItem as SessionMessagesResponseItem,
)
from .tui_clear_prompt_response import TuiClearPromptResponse as TuiClearPromptResponse
from .tui_control_next_response import TuiControlNextResponse as TuiControlNextResponse
from .tui_select_session_params import TuiSelectSessionParams as TuiSelectSessionParams
from .v2_provider_list_response import V2ProviderListResponse as V2ProviderListResponse
from .v2_session_history_params import V2SessionHistoryParams as V2SessionHistoryParams
from .global_config_get_response import GlobalConfigGetResponse as GlobalConfigGetResponse
from .pty_connect_token_response import PtyConnectTokenResponse as PtyConnectTokenResponse
from .session_summarize_response import SessionSummarizeResponse as SessionSummarizeResponse
from .session_update_part_params import SessionUpdatePartParams as SessionUpdatePartParams
from .sync_history_list_response import SyncHistoryListResponse as SyncHistoryListResponse
from .tui_append_prompt_response import TuiAppendPromptResponse as TuiAppendPromptResponse
from .tui_execute_command_params import TuiExecuteCommandParams as TuiExecuteCommandParams
from .tui_open_sessions_response import TuiOpenSessionsResponse as TuiOpenSessionsResponse
from .tui_submit_prompt_response import TuiSubmitPromptResponse as TuiSubmitPromptResponse
from .v2_reference_list_response import V2ReferenceListResponse as V2ReferenceListResponse
from .v2_session_active_response import V2SessionActiveResponse as V2SessionActiveResponse
from .v2_session_create_response import V2SessionCreateResponse as V2SessionCreateResponse
from .v2_session_events_response import V2SessionEventsResponse as V2SessionEventsResponse
from .v2_session_messages_params import V2SessionMessagesParams as V2SessionMessagesParams
from .v2_session_prompt_response import V2SessionPromptResponse as V2SessionPromptResponse
from .file_part_source_text_param import FilePartSourceTextParam as FilePartSourceTextParam
from .provider_auth_authorization import ProviderAuthAuthorization as ProviderAuthAuthorization
from .session_prompt_async_params import SessionPromptAsyncParams as SessionPromptAsyncParams
from .tui_control_response_params import TuiControlResponseParams as TuiControlResponseParams
from .tui_select_session_response import TuiSelectSessionResponse as TuiSelectSessionResponse
from .v2_credential_update_params import V2CredentialUpdateParams as V2CredentialUpdateParams
from .v2_event_subscribe_response import V2EventSubscribeResponse as V2EventSubscribeResponse
from .v2_integration_get_response import V2IntegrationGetResponse as V2IntegrationGetResponse
from .v2_session_context_response import V2SessionContextResponse as V2SessionContextResponse
from .v2_session_history_response import V2SessionHistoryResponse as V2SessionHistoryResponse
from .v2_session_message_response import V2SessionMessageResponse as V2SessionMessageResponse
from .project_directories_response import ProjectDirectoriesResponse as ProjectDirectoriesResponse
from .session_delete_part_response import SessionDeletePartResponse as SessionDeletePartResponse
from .tui_execute_command_response import TuiExecuteCommandResponse as TuiExecuteCommandResponse
from .v2_integration_list_response import V2IntegrationListResponse as V2IntegrationListResponse
from .v2_session_messages_response import (
    V2SessionMessagesResponse as V2SessionMessagesResponse,
    V2SessionMessagesResponseCursor as V2SessionMessagesResponseCursor,
)
from .tui_control_response_response import TuiControlResponseResponse as TuiControlResponseResponse
from .v2_project_copy_create_params import V2ProjectCopyCreateParams as V2ProjectCopyCreateParams
from .v2_project_copy_remove_params import V2ProjectCopyRemoveParams as V2ProjectCopyRemoveParams
from .v2_pty_connect_token_response import V2PtyConnectTokenResponse as V2PtyConnectTokenResponse
from .provider_oauth_callback_params import ProviderOAuthCallbackParams as ProviderOAuthCallbackParams
from .v2_session_revert_stage_params import V2SessionRevertStageParams as V2SessionRevertStageParams
from .v2_session_switch_agent_params import V2SessionSwitchAgentParams as V2SessionSwitchAgentParams
from .v2_session_switch_model_params import V2SessionSwitchModelParams as V2SessionSwitchModelParams
from .provider_oauth_authorize_params import ProviderOAuthAuthorizeParams as ProviderOAuthAuthorizeParams
from .session_delete_message_response import SessionDeleteMessageResponse as SessionDeleteMessageResponse
from .v2_permission_saved_list_params import V2PermissionSavedListParams as V2PermissionSavedListParams
from .v2_project_copy_create_response import V2ProjectCopyCreateResponse as V2ProjectCopyCreateResponse
from .experimental_session_list_params import ExperimentalSessionListParams as ExperimentalSessionListParams
from .provider_oauth_callback_response import ProviderOAuthCallbackResponse as ProviderOAuthCallbackResponse
from .v2_session_question_reply_params import V2SessionQuestionReplyParams as V2SessionQuestionReplyParams
from .v2_session_revert_stage_response import V2SessionRevertStageResponse as V2SessionRevertStageResponse
from .experimental_console_get_response import ConsoleState as ConsoleState
from .session_respond_permission_params import SessionRespondPermissionParams as SessionRespondPermissionParams
from .v2_integration_connect_key_params import V2IntegrationConnectKeyParams as V2IntegrationConnectKeyParams
from .v2_permission_saved_list_response import V2PermissionSavedListResponse as V2PermissionSavedListResponse
from .v2_question_request_list_response import V2QuestionRequestListResponse as V2QuestionRequestListResponse
from .v2_session_question_list_response import V2SessionQuestionListResponse as V2SessionQuestionListResponse
from .experimental_capabilities_response import ExperimentalCapabilitiesResponse as ExperimentalCapabilitiesResponse
from .experimental_session_list_response import (
    GlobalSession as GlobalSession,
    GlobalSessionTime as GlobalSessionTime,
    GlobalSessionModel as GlobalSessionModel,
    GlobalSessionShare as GlobalSessionShare,
    GlobalSessionRevert as GlobalSessionRevert,
    GlobalSessionTokens as GlobalSessionTokens,
    GlobalSessionProject as GlobalSessionProject,
    GlobalSessionSummary as GlobalSessionSummary,
    GlobalSessionTokensCache as GlobalSessionTokensCache,
    ExperimentalSessionListResponse as ExperimentalSessionListResponse,
)
from .experimental_workspace_warp_params import ExperimentalWorkspaceWarpParams as ExperimentalWorkspaceWarpParams
from .v2_session_permission_get_response import V2SessionPermissionGetResponse as V2SessionPermissionGetResponse
from .v2_session_permission_reply_params import V2SessionPermissionReplyParams as V2SessionPermissionReplyParams
from .experimental_resource_list_response import (
    McpResource as McpResource,
    ExperimentalResourceListResponse as ExperimentalResourceListResponse,
)
from .session_respond_permission_response import (
    SessionRespondPermissionResponse as SessionRespondPermissionResponse,
)
from .v2_integration_connect_oauth_params import V2IntegrationConnectOauthParams as V2IntegrationConnectOauthParams
from .v2_permission_request_list_response import V2PermissionRequestListResponse as V2PermissionRequestListResponse
from .v2_session_permission_create_params import V2SessionPermissionCreateParams as V2SessionPermissionCreateParams
from .v2_session_permission_list_response import V2SessionPermissionListResponse as V2SessionPermissionListResponse
from .experimental_workspace_create_params import ExperimentalWorkspaceCreateParams as ExperimentalWorkspaceCreateParams
from .experimental_workspace_list_response import (
    Workspace as Workspace,
    ExperimentalWorkspaceListResponse as ExperimentalWorkspaceListResponse,
)
from .mcp_status_needs_client_registration import (
    MCPStatusNeedsClientRegistration as MCPStatusNeedsClientRegistration,
)
from .v2_integration_connect_oauth_response import (
    V2IntegrationConnectOauthResponse as V2IntegrationConnectOauthResponse,
)
from .v2_session_permission_create_response import (
    V2SessionPermissionCreateResponse as V2SessionPermissionCreateResponse,
)
from .experimental_console_switch_org_params import (
    ExperimentalConsoleSwitchOrgParams as ExperimentalConsoleSwitchOrgParams,
)
from .experimental_workspace_create_response import (
    ExperimentalWorkspaceCreateResponse as ExperimentalWorkspaceCreateResponse,
)
from .experimental_workspace_remove_response import (
    ExperimentalWorkspaceRemoveResponse as ExperimentalWorkspaceRemoveResponse,
)
from .experimental_workspace_status_response import (
    WorkspaceEventConnectionStatus as WorkspaceEventConnectionStatus,
    ExperimentalWorkspaceStatusResponse as ExperimentalWorkspaceStatusResponse,
)
from .v2_integration_attempt_complete_params import (
    V2IntegrationAttemptCompleteParams as V2IntegrationAttemptCompleteParams,
)
from .v2_integration_attempt_status_response import (
    V2IntegrationAttemptStatusResponse as V2IntegrationAttemptStatusResponse,
)
from .experimental_console_list_orgs_response import (
    ConsoleOrg as ConsoleOrg,
    ExperimentalConsoleListOrgsResponse as ExperimentalConsoleListOrgsResponse,
)
from .experimental_console_switch_org_response import (
    ExperimentalConsoleSwitchOrgResponse as ExperimentalConsoleSwitchOrgResponse,
)
from .experimental_session_background_response import (
    ExperimentalSessionBackgroundResponse as ExperimentalSessionBackgroundResponse,
)
from .experimental_workspace_adapter_list_response import (
    WorkspaceAdapter as WorkspaceAdapter,
    ExperimentalWorkspaceAdapterListResponse as ExperimentalWorkspaceAdapterListResponse,
)
from .experimental_control_plane_move_session_params import (
    MoveSessionDestination as MoveSessionDestination,
    ExperimentalControlPlaneMoveSessionParams as ExperimentalControlPlaneMoveSessionParams,
)
from .experimental_project_copy_generate_name_params import (
    ExperimentalProjectCopyGenerateNameParams as ExperimentalProjectCopyGenerateNameParams,
)
from .experimental_project_copy_generate_name_response import (
    ExperimentalProjectCopyGenerateNameResponse as ExperimentalProjectCopyGenerateNameResponse,
)
