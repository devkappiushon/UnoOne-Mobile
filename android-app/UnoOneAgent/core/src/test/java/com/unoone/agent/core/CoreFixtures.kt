// UnoOne Mobile public edition. Test data for the standalone Android build.
package com.unoone.agent.core

import java.io.File

/** Use Gradle's test resources even when this checkout sits inside a larger workspace. */
internal object CoreFixtures {
    fun file(path: String): File {
        val resource = checkNotNull(javaClass.getResource("/fixtures/$path")) {
            "Missing Android test fixture: $path"
        }
        return File(resource.toURI())
    }

    fun admission(): File = System.getProperty("model.admission.fixture")?.let(::File)
        ?: file("admission/admission-v1.json")
}
