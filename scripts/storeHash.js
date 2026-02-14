const hre = require("hardhat");

async function main() {
  const contractAddress = "0x5FbDB2315678afecb367f032d93F642f64180aa3";

  const contract = await hre.ethers.getContractAt(
    "LogIntegrity",
    contractAddress
  );

  const hash = "4a5b40bc8512873e8381de9cceb089fc0c2002b7db1b56d660b08faee7dc30cc";

  const tx = await contract.storeHash(hash);
  await tx.wait();

  console.log("Hash stored successfully!");
}

main();
