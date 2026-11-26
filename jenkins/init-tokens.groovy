import hudson.init.InitMilestone
import hudson.model.User
import jenkins.model.Jenkins
import jenkins.security.ApiTokenProperty

def installTokens = {
    def ensureToken = { String userId, String tokenName, String plain ->
        if (plain == null || plain.trim().isEmpty()) {
            throw new IllegalStateException("Missing API token for " + userId)
        }
        def user = User.get(userId, false)
        if (user == null) {
            throw new IllegalStateException("Jenkins user was not created: " + userId)
        }
        def prop = user.getProperty(ApiTokenProperty.class)
        if (prop == null) {
            prop = new ApiTokenProperty()
            user.addProperty(prop)
        }
        def named = prop.tokenStore.tokenListSortedByName.find { it.name == tokenName }
        if (named != null) {
            return
        }
        prop.addFixedNewToken(tokenName, plain.trim())
    }

    ensureToken("mcp-reader", "mcp-reader", System.getenv("MCP_READER_API_TOKEN"))
    ensureToken("seed-builder", "seed-builder", System.getenv("SEED_API_TOKEN"))
    println("API tokens are installed for mcp-reader and seed-builder")
}

Thread.start {
    def ready = false
    for (int attempt = 0; attempt < 120; attempt++) {
        if (Jenkins.instance.getInitLevel() == InitMilestone.COMPLETED) {
            ready = true
            break
        }
        sleep(1000)
    }
    if (!ready) {
        println("API token setup timed out before Jenkins finished starting")
        return
    }
    try {
        installTokens()
    } catch (Exception failure) {
        println("API token setup failed: " + failure.getClass().getName() + ": " + failure.message)
    }
}
