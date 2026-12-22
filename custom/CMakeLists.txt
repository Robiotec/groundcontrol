# ============================================================================
# Robiotec Custom Build
# Branding resources and the plugin that applies them
# ============================================================================

message(STATUS "QGC: Adding Robiotec custom resources")

# custom.qrc holds replacements for stock resources under the /Custom prefix; CustomPlugin
# redirects requests for the stock path to them. InstrumentValueIcons.qrc only adds new icons.
target_sources(${CMAKE_PROJECT_NAME} PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/custom.qrc" "${CMAKE_CURRENT_SOURCE_DIR}/resources/instrumentValueIcons/InstrumentValueIcons.qrc")

set(CUSTOM_SOURCES "${CMAKE_CURRENT_SOURCE_DIR}/src/CustomPlugin.cc" "${CMAKE_CURRENT_SOURCE_DIR}/src/CustomPlugin.h" PARENT_SCOPE)

set(CUSTOM_INCLUDE_DIRECTORIES "${CMAKE_CURRENT_SOURCE_DIR}/src" PARENT_SCOPE)

set(CUSTOM_DEFINITIONS QGC_CUSTOM_BUILD CUSTOMHEADER="CustomPlugin.h" CUSTOMCLASS=CustomPlugin PARENT_SCOPE)
