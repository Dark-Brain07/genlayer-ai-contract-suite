import { createClient } from 'genlayer-js';

// If 'studionet' fails to import, you might need to use 'simulator' depending on your genlayer-js version.
import { studionet } from 'genlayer-js/chains';

export const AI_BOUNCER_CONTRACT_ADDRESS = "0xe477e48Cf148Fc0893D69838facd4C22dDEA1B60";

export async function askBouncer(playerName, excuse) {
  if (typeof window.ethereum === 'undefined') {
    throw new Error("MetaMask is not installed. Please install it to play.");
  }

  try {
    // 1. Request account access from MetaMask
    const accounts = await window.ethereum.request({ method: 'eth_requestAccounts' });
    const userAccount = accounts[0];

    // 2. Initialize the GenLayer client using the official chain preset
    // We pass the provider (window.ethereum) so genlayer-js knows to prompt MetaMask
    const writeClient = createClient({
      chain: studionet,
      account: userAccount,
      // If genlayer-js requires explicit provider passing
      provider: window.ethereum 
    });

    // 3. Inform the client to connect the wallet to the right network
    // This handles the network switching popup in MetaMask automatically
    try {
      await writeClient.connect("studionet");
    } catch (e) {
      console.warn("Network switch skipped or handled elsewhere:", e);
    }

    // 4. Call the intelligent contract
    const response = await writeClient.writeContract({
      address: AI_BOUNCER_CONTRACT_ADDRESS,
      functionName: 'try_to_enter',
      args: [playerName, excuse],
      value: BigInt(0), // Using BigInt(0) to ensure strict compatibility
    });
    
    return response;
  } catch (error) {
    console.error("GenLayer Interaction Error:", error);
    throw error;
  }
}
