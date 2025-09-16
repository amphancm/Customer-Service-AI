<template>
  <div
    class="flex min-h-screen items-center justify-center  from-red-600 via-red-400 to-white px-4 w-full lg:w-1/2"
  >
    <div
      class="w-full max-w-md bg-white rounded-[30px] shadow-lg flex flex-col justify-center p-6 sm:p-8"
    >
      <!-- Header -->
      <h2
        class="text-2xl sm:text-3xl font-bold text-customSildboxred flex items-center justify-center mb-2"
      >
        <img
          src="@/assets/icons/Rectangle 3466563.png"
          class="mr-3 w-14 h-14 sm:w-16 sm:h-16"
          alt="Logo"
        />
        Natachat
        <span class="text-black font-bold ml-2 sm:ml-3">AI</span>
      </h2>

      <span
        class="block text-xs sm:text-sm text-gray-500 mb-6 text-center sm:text-left"
      >
        Please login to continue
      </span>

      <!-- Form -->
      <form @submit.prevent="handleLogin" class="space-y-4">
        <!-- Username -->
        <div>
          <label
            for="username"
            class="block text-sm font-Promt text-gray-700 mb-1"
          >
            Username
          </label>
          <input
            v-model="username"
            type="text"
            id="username"
            class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-customSildboxred focus:border-customSildboxred"
            placeholder="Enter your username"
            required
          />
        </div>

        <!-- Password -->
        <div>
          <label
            for="password"
            class="block text-sm font-Promt text-gray-700 mb-1"
          >
            Password
          </label>
          <div class="relative">
            <input
              v-model="password"
              :type="showLineKey ? 'text' : 'password'"
              id="password"
              class="w-full px-3 py-2 pr-10 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-customSildboxred focus:border-customSildboxred"
              placeholder="Enter your password"
              required
            />
            <button
              type="button"
              @click="showLineKey = !showLineKey"
              class="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-500"
            >
              <span v-if="showLineKey">
                <img
                  src="@/assets/icons/eye (1).png"
                  alt="Hide"
                  class="w-5 h-5"
                />
              </span>
              <span v-else>
                <img
                  src="@/assets/icons/eye-crossed.png"
                  alt="Show"
                  class="w-5 h-5"
                />
              </span>
            </button>
          </div>
        </div>

        <!-- Remember me -->
        <div class="flex items-center">
          <input
            v-model="remember"
            type="checkbox"
            id="remember"
            class="h-4 w-4 text-customSildboxred focus:ring-customSildboxred border-gray-300 rounded"
          />
          <label for="remember" class="ml-2 block text-sm text-gray-900">
            Remember me
          </label>
        </div>

        <!-- Login Button -->
        <button
          type="submit"
          class="w-full bg-customSildboxred text-white py-2 px-4 rounded-xl hover:bg-red-700 transition font-bold"
        >
          Login
        </button>
      </form>
    </div>
  </div>
</template>

<script lang="ts" setup>
import router from "@/router";
import { useAuthenticationStore } from "@/stores/authentication";
import { onMounted, ref } from "vue";

const showLineKey = ref(false);
const username = ref("");
const password = ref("");
const remember = ref(false);
const authenticationStore = useAuthenticationStore();

onMounted(() => {
  const token = ref(localStorage.getItem("token"));
  if (token.value) {
    router.push({ path: "/" }).catch((err) => console.error(err));
  }
});

const handleLogin = async () => {
  await authenticationStore.login({
    username: username.value,
    password: password.value,
    remember: remember.value,
  });

  const token = ref(localStorage.getItem("token"));
  if (token.value) {
    await authenticationStore.getProfile();
    router.push({ path: "/" }).catch((err) => console.error(err));
  } else {
    console.error("Token is missing in localStorage.");
    router.push({ path: "/login" }).catch((err) => console.error(err));
  }
};
</script>

<style scoped>
/* Full background gradient fallback (for non-Tailwind browsers) */
body {
  background: linear-gradient(to bottom, #dc2626, #fca5a5, #ffffff);
}
</style>
