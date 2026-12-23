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

# Android takes one package directory, so lay the Robiotec icon and splash screen over a copy of the stock one.
if(ANDROID)
    set(_robiotec_android_dir "${CMAKE_BINARY_DIR}/${QGC_CUSTOM_DIR}/android")
    file(REMOVE_RECURSE "${_robiotec_android_dir}")
    file(COPY "${CMAKE_SOURCE_DIR}/android/" DESTINATION "${_robiotec_android_dir}")
    # Not file(COPY): it skips files whose timestamps match, and a fresh checkout gives both copies the same one.
    execute_process(
        COMMAND "${CMAKE_COMMAND}" -E copy_directory "${CMAKE_CURRENT_SOURCE_DIR}/android" "${_robiotec_android_dir}"
        COMMAND_ERROR_IS_FATAL ANY
    )
    set(QGC_ANDROID_PACKAGE_SOURCE_DIR "${_robiotec_android_dir}" PARENT_SCOPE)
endif()
