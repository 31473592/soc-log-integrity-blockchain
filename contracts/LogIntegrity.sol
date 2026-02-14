// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract LogIntegrity {
    string public lastHash;

    function storeHash(string memory _hash) public {
        lastHash = _hash;
    }

    function getHash() public view returns (string memory) {
        return lastHash;
    }
}
