const hre = require("hardhat");
const fs = require("fs");
const crypto = require("crypto");

async function main() {
  const LogIntegrity = await hre.ethers.getContractFactory("LogIntegrity");
  const contract = await LogIntegrity.deploy();
  await contract.deployed();

  console.log("Contract deployed to:", contract.address);

  const data = fs.readFileSync("system.log");
  const hash = crypto.createHash("sha256").update(data).digest("hex");

  console.log("Generated hash:", hash);

  const tx = await contract.storeHash(hash);
  await tx.wait();

  console.log("Hash stored on blockchain!");
  fs.writeFileSync("stored_hash.txt", hash);
  console.log("Hash saved locally!");
}

main().catch(console.error);

