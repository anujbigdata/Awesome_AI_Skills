---
name: compose-navigation
description: >-
  Type-safe Compose Navigation for Android and KMP: routes, feature nav graphs, cross-feature
  callbacks, and platform back/deep-link behavior. Use when adding screens or navigation, defining
  routes, or wiring nav graphs.
metadata:
  author: "Anuj Singh (@AnujBigData)"
---

# Compose Navigation (Android & KMP)

Type-safe Compose Navigation for both Android-only apps and KMP shared modules. The patterns below use Jetpack Navigation (`androidx.navigation`) on Android and its multiplatform equivalent (`org.jetbrains.androidx.navigation`) in shared KMP code.

## Principles

- **Type-safe navigation** with `@Serializable` route objects (KotlinX Serialization).
- **One nav graph per feature**, defined in the feature's `presentation` module.
- Feature nav graphs are assembled in one place — `:composeApp` (`commonMain`, inside the shared `App()` composable) for KMP, or `:app` for Android-only projects.
- Navigation **within** a feature uses a `NavController` passed into the feature nav graph.
- Feature-to-feature navigation uses **callbacks**, keeping features decoupled.

---

## Dependency

Use the multiplatform navigation artifact in `commonMain` (added by the `cmp.feature` convention plugin):

```
org.jetbrains.androidx.navigation:navigation-compose
```

Do **not** use `androidx.navigation:navigation-compose` in shared code — it is Android-only. Imports are unchanged (`androidx.navigation.NavController`, `androidx.navigation.NavGraphBuilder`, `androidx.navigation.compose.NavHost`, `androidx.navigation.compose.composable`, `androidx.navigation.compose.navigation`, `androidx.navigation.toRoute`). Every module that declares routes needs the KotlinX Serialization plugin (applied by `kmp.library`).

**Android-only projects:** use `androidx.navigation:navigation-compose` and wire the graphs in `:app`.

---

## Route Objects

Define routes as `@Serializable` objects or data classes in the feature's `presentation` module:

```kotlin
// feature:notes:presentation
@Serializable object NoteListRoute
@Serializable data class NoteDetailRoute(val noteId: String)
```

Use `data object` for screens with no parameters, `data class` for screens with arguments.

---

## Feature Nav Graph

Each feature exposes a `NavGraphBuilder` extension function:

```kotlin
// feature:notes:presentation
fun NavGraphBuilder.notesGraph(
    navController: NavController,
    onNavigateToEditor: (String) -> Unit  // callback for cross-feature navigation
) {
    navigation<NoteListRoute>(startDestination = NoteListRoute) {
        composable<NoteListRoute> {
            NoteListRoot(
                onNavigateToDetail = { navController.navigate(NoteDetailRoute(it)) }
            )
        }
        composable<NoteDetailRoute> { backStackEntry ->
            val route: NoteDetailRoute = backStackEntry.toRoute()
            NoteDetailRoot(
                noteId = route.noteId,
                onNavigateToEditor = onNavigateToEditor
            )
        }
    }
}
```

---

## Wiring in the app graph

All feature nav graphs are assembled in one place — `:composeApp` (`commonMain`, inside `App()`) for KMP, or `:app` for Android-only projects:

```kotlin
// :composeApp (commonMain) for KMP, or :app for Android-only projects
val navController = rememberNavController()
NavHost(navController, startDestination = NoteListRoute) {
    notesGraph(
        navController = navController,
        onNavigateToEditor = { navController.navigate(EditorRoute(it)) }
    )
    editorGraph(navController)
}
```

Cross-feature navigation is always expressed as a lambda callback — never by importing a route from another feature module.

---

## Passing Arguments & ViewModel Route Extraction

For simple scalar arguments, use `@Serializable data class` routes:

```kotlin
@Serializable data class NoteDetailRoute(val noteId: String)

// Navigate
navController.navigate(NoteDetailRoute(noteId = "abc123"))

// Option 1: Extract in the NavGraphBuilder destination
composable<NoteDetailRoute> { backStackEntry ->
    val route: NoteDetailRoute = backStackEntry.toRoute()
    NoteDetailRoot(noteId = route.noteId)
}

// Option 2: Extract directly inside the ViewModel via SavedStateHandle (recommended when the VM owns the ID)
class NoteDetailViewModel(
    savedStateHandle: SavedStateHandle,
    private val noteRepository: NoteRepository
) : ViewModel() {
    private val route = savedStateHandle.toRoute<NoteDetailRoute>()
    private val noteId = route.noteId
}
```

Prefer `savedStateHandle.toRoute<NoteDetailRoute>()` in the ViewModel whenever the ViewModel needs the route parameters — it keeps `NoteDetailRoot` free of manual `noteId` plumbing and eliminates raw string keys (`savedStateHandle["noteId"]`). Koin's `viewModelOf` supplies `SavedStateHandle` automatically on both Android and iOS.

For structured parameters (rare — prefer passing IDs), define a custom `NavType<T>` via `typeMap` using KotlinX Serialization rather than putting raw JSON into strings by hand. Avoid passing large domain objects via navigation — pass IDs and load data in the destination ViewModel.

### Navigation 3 (Android-only / forward readiness)

On Android-only projects migrating to Jetpack Navigation 3 (`androidx.navigation3`), routes remain `@Serializable` keys implementing `NavKey`, backed by a developer-owned `NavBackStack` (`rememberNavBackStack(...)`) and `NavDisplay` with `entryProvider`. Keep the same feature-decoupled callback boundary between features either way.

---

## Platform Behavior

- **Back navigation**: Android system back and predictive back work as usual. On iOS the edge swipe-back gesture is handled by the navigation library — no extra code. iOS has no system back button, so every non-root screen needs a visible back button in its top bar.
- **Intercepting back**: `androidx.activity.compose.BackHandler` is not available in `commonMain`. Use the multiplatform back handler from `org.jetbrains.compose.ui:ui-backhandler`.
- **Deep links & verification**: routes are shared via `navDeepLink<NoteDetailRoute>(basePath = "https://app.example.com/notes")`; the incoming URL arrives per platform and is treated as untrusted input (validate IDs/params before acting on them):
  - **Android (`:androidApp`)**: declare `<intent-filter android:autoVerify="true">` in `AndroidManifest.xml`, host `/.well-known/assetlinks.json` for App Links, and forward `intent` to `navController.handleDeepLink(intent)`. Verify locally with `adb shell am start -a android.intent.action.VIEW -d "<url>" <applicationId>`.
  - **iOS (`iosApp`)**: configure the `Associated Domains` entitlement (`applinks:<domain>`) + `apple-appsite-association` for Universal Links, catch links in SwiftUI `.onOpenURL { url in ... }`, and forward the URI/route into the shared KMP navigation handler (for example `ExternalUriHandler.onNewUri(url.absoluteString)`).
- **`:androidApp` contains no navigation code** — it only hosts `App()`.

---

## Naming Conventions

| Thing | Convention | Example |
|---|---|---|
| Nav route | `<Screen>Route` | `NoteListRoute`, `NoteDetailRoute` |
| Feature nav graph | `<feature>Graph(...)` on `NavGraphBuilder` | `notesGraph(...)` |

---

## Checklist: Adding Navigation to a New Feature

- [ ] Define `@Serializable` route objects for each screen in `feature:presentation`
- [ ] Add feature nav graph function (`NavGraphBuilder.<feature>Graph(...)`)
- [ ] Pass `NavController` for intra-feature navigation
- [ ] Expose cross-feature destinations as lambda callbacks (not direct route imports)
- [ ] Wire nav graph and cross-feature callbacks in the app-level `NavHost` (`:composeApp` for KMP, `:app` for Android-only)
- [ ] Extract route parameters via `toRoute<T>()` (`backStackEntry.toRoute()` or `savedStateHandle.toRoute<T>()` in the ViewModel) instead of raw string keys
- [ ] Every non-root screen has a visible back button (iOS has no system back)
- [ ] If deep links are supported, verify App Links (`assetlinks.json` + `autoVerify`) on Android, Universal Links (`onOpenURL` + Associated Domains) on iOS, and validate parsed route arguments
